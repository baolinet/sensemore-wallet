import imaplib
import smtplib
import email
from email.header import decode_header, Header
from email.utils import parseaddr
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import platform

class EmailClient:
    def __init__(self, email_account, auth_code, 
                 imap_server, imap_port=993, 
                 smtp_server=None, smtp_port=465):
        self.email_account = email_account
        self.auth_code = auth_code
        self.imap_server_host = imap_server
        self.imap_port = imap_port
        
        self.smtp_server_host = smtp_server
        self.smtp_port = smtp_port
        
        self.imap_conn = None

    def _decode_str(self, s):
        """解码邮件头字符串"""
        if s is None:
            return ""
        
        try:
            decoded_list = decode_header(s)
        except Exception:
            return str(s)
            
        result = ""
        for value, charset in decoded_list:
            if charset:
                if isinstance(value, bytes):
                    try:
                        value = value.decode(charset)
                    except (LookupError, UnicodeDecodeError):
                         try:
                             value = value.decode('utf-8', errors='replace')
                         except:
                             value = value.decode('gbk', errors='replace')
            else:
                if isinstance(value, bytes):
                    try:
                        value = value.decode('utf-8')
                    except:
                        value = str(value)
            
            if isinstance(value, bytes):
                 value = value.decode('utf-8', errors='ignore')
                 
            result += value
        return result

    def _get_email_body(self, msg):
        """提取邮件正文"""
        content = ""
        html_content = ""
        try:
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition"))
                    
                    if 'attachment' in content_disposition:
                        continue
                        
                    if content_type == 'text/plain':
                        payload = part.get_payload(decode=True)
                        charset = part.get_content_charset() or 'utf-8'
                        content += payload.decode(charset, errors='ignore')
                    elif content_type == 'text/html':
                         payload = part.get_payload(decode=True)
                         charset = part.get_content_charset() or 'utf-8'
                         html_content += payload.decode(charset, errors='ignore')
            else:
                content_type = msg.get_content_type()
                payload = msg.get_payload(decode=True)
                charset = msg.get_content_charset() or 'utf-8'
                if content_type == 'text/plain':
                    content = payload.decode(charset, errors='ignore')
                elif content_type == 'text/html':
                    html_content = payload.decode(charset, errors='ignore')

            # 优先返回纯文本，如果没有则返回 HTML
            return content.strip() if content else html_content.strip()
        except Exception as e:
            return f"[解析错误: {str(e)}]"

    def connect(self):
        """连接到 IMAP 服务器"""
        if not self.imap_conn:
            try:
                self.imap_conn = imaplib.IMAP4_SSL(self.imap_server_host, self.imap_port)
                self.imap_conn.login(self.email_account, self.auth_code)
                print(f"✅ 已连接到 IMAP: {self.imap_server_host}")
            except Exception as e:
                print(f"❌ 连接 IMAP 失败: {e}")
                raise

    def close(self):
        """关闭连接"""
        if self.imap_conn:
            try:
                self.imap_conn.close()
            except:
                pass
            try:
                self.imap_conn.logout()
            except:
                pass
            self.imap_conn = None
            print("连接已关闭")

    def get_emails(self, folder='INBOX', limit=10, only_unseen=False):
        """
        获取邮件列表
        :param folder: 文件夹名称
        :param limit: 获取最新的 X 封邮件
        :param only_unseen: 是否只获取未读邮件
        """
        if not self.imap_conn:
            self.connect()
            
        try:
            self.imap_conn.select(folder, readonly=True)
            
            criteria = 'UNSEEN' if only_unseen else 'ALL'
            status, messages = self.imap_conn.search(None, criteria)
            
            if status != 'OK':
                return []
                
            email_ids = messages[0].split()
            # 倒序取最新的
            latest_ids = email_ids[::-1][:limit]
            
            results = []
            for e_id in latest_ids:
                status, msg_data = self.imap_conn.fetch(e_id, '(RFC822)')
                if status != 'OK': 
                    continue
                    
                raw_email = msg_data[0][1]
                msg = email.message_from_bytes(raw_email)
                
                subject = self._decode_str(msg.get("Subject"))
                from_header = self._decode_str(msg.get("From"))
                date_header = self._decode_str(msg.get("Date"))
                body = self._get_email_body(msg)
                
                _, sender_addr = parseaddr(from_header)

                results.append({
                    "id": e_id,
                    "subject": subject,
                    "from": from_header,
                    "sender_email": sender_addr,
                    "date": date_header,
                    "body": body,
                    "msg_obj": msg
                })
                
            return results
        except Exception as e:
            print(f"❌ 获取邮件列表失败: {e}")
            return []

    def reply_email(self, original_subject, to_email, reply_content, 
                    content_type='plain', attachments=None):
        """
        发送回复邮件
        """
        if not self.smtp_server_host:
            print("❌ 未配置 SMTP 服务器")
            return False

        _, clean_to_email = parseaddr(to_email)
        if not clean_to_email or '@' not in clean_to_email:
             print(f"❌ 无效收件人: {to_email}")
             return False
        
        # 确保收件人是 ASCII
        if not clean_to_email.isascii():
            print(f"❌ 无效收件人(非ASCII): {clean_to_email}")
            return False

        msg = MIMEMultipart()
        
        full_subject = original_subject if original_subject.lower().startswith("re:") else "Re: " + original_subject
        msg['Subject'] = Header(full_subject, 'utf-8')
        msg['From'] = self.email_account
        msg['To'] = clean_to_email
        
        msg.attach(MIMEText(reply_content, content_type, 'utf-8'))
        
        if attachments:
            for file_path in attachments:
                if not os.path.exists(file_path):
                    continue
                try:
                    with open(file_path, "rb") as f:
                        part = MIMEBase('application', 'octet-stream')
                        part.set_payload(f.read())
                    encoders.encode_base64(part)
                    filename = os.path.basename(file_path)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename="{filename}"'
                    )
                    msg.attach(part)
                except Exception as e:
                    print(f"⚠️ 添加附件失败 {file_path}: {e}")

        try:
            server = smtplib.SMTP_SSL(self.smtp_server_host, self.smtp_port)
            server.login(self.email_account, self.auth_code)
            server.sendmail(self.email_account, [clean_to_email], msg.as_string())
            server.quit()
            print(f"✅ 回复发送成功 -> {clean_to_email}")
            return True
        except Exception as e:
            print(f"❌ 发送失败: {e}")
            return False
