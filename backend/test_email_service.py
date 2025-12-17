from utils.email_service import EmailClient
import os

def test_email_service():
    # 配置信息
    account = "libaohome@yeah.net"
    auth = "保密信息"
    imap_svr = "imap.yeah.net"
    smtp_svr = "smtp.yeah.net"
    
    # 实例化
    print("Step 1: 初始化 EmailClient...")
    client = EmailClient(account, auth, imap_svr, smtp_server=smtp_svr)
    
    try:
        # 1. 简单连接测试 (获取列表)
        print("\nStep 2: 测试 IMAP 连接与获取邮件列表...")
        recent_emails = client.get_emails(limit=3, only_unseen=False)
        print(f"✅ 获取到 {len(recent_emails)} 封邮件")
        for i, mail in enumerate(recent_emails):
            print(f"   [{i+1}] {mail['subject']} (From: {mail['from']})")

        # 2. 如果存在邮件，进行模拟回复参数构建测试 (不真的发送，以免打扰别人，或者我们可以发给自己)
        # 这里演示发给自己一封测试邮件，然后尝试对其回复
        print("\nStep 3: 测试 SMTP 发送功能 (给自己的邮箱发一封测试信)...")
        # 直接使用底层的 reply_email 逻辑发一封“回复”给自己的主账号
        # 模拟场景：给 'bao.li001@ke.com' 发送一封带附件的信
        
        test_file = "test_attachment_unit.txt"
        with open(test_file, "w") as f:
            f.write("Unit test attachment content.")
            
        target_email = "bao.li001@ke.com"
        subject = "Unit Test Email Service"
        content = "<h2>Test Content</h2><p>This is a test email sent from unit test script.</p>"
        
        success = client.reply_email(
            original_subject=subject,
            to_email=target_email,
            reply_content=content,
            content_type="html",
            attachments=[test_file]
        )
        
        if success:
            print("✅ 邮件发送成功")
        else:
            print("❌ 邮件发送失败")
            
        # 清理
        if os.path.exists(test_file):
            os.remove(test_file)
            
    except Exception as e:
        print(f"❌ 测试过程中发生异常: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    test_email_service()
