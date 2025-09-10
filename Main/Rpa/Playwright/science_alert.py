from playwright.sync_api import sync_playwright
import requests
import yagmail

class Spider:
    
    def __init__(self):
        self.timeout_value = 60000
        self.count = 1
        self.spdlist = []
        self.result = None
    def spd(self):
        with sync_playwright() as driver:
            # 开启broswer
            browser = driver.chromium.launch(headless=True, timeout = self.timeout_value)
            # 创建浏览器上下文
            # 请求头
            headers = {
                "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
            }
            context = browser.new_context(extra_http_headers=headers)
            
            print("正在打开浏览器")
            page = context.new_page()
            page.set_default_timeout(self.timeout_value)

            # 导航至指定页面
            print("正在导航至https://www.sciencealert.com/archive")
            page.goto(
                "https://www.sciencealert.com/archive", 
                timeout = self.timeout_value
                )
            try:
                single = page.locator(".container-posts .list-of-days a").all()

                for _ in single:
                    title = _.inner_text()
                    href = _.get_attribute("href")
                    print(f"第{self.count}篇文章:标题:{title} 链接:{href}\n")
                    self.yagtitle = f"{title}解读"
                    self.result = f"标题:{title} 链接:{href}"
                    self.SendMail()
                    self.count += 1
            except Exception as e:
                print(e)
        
    def Ai(self):
        print("正在解读...")
        url = "https://api.siliconflow.cn/v1/messages"

        payload = {
            "model": "deepseek-ai/DeepSeek-R1",
            "messages": [
                {
                    "role": "user",
                    "content": f"请访问链接，解读{self.result}\n以上内容并总结。先输出文章标题和链接，再输出总结"
                }
            ],
            "max_tokens": 8192
        }
        headers = {
            # TODO: 请替换为您的SiliconFlow API密钥
            "Authorization": "Bearer your_api_key_here",
            "Content-Type": "application/json"
        }

        response = requests.post(url, json=payload, headers=headers)

        print(f"第{self.count}篇文章解读:\n{response.json()}\n\n")
        return response.json()

    def SendMail(self):

        # TODO: 请替换为您的邮箱地址
        email = "your_email@qq.com"
        # TODO: 请替换为您的邮箱密码或应用专用密码
        password = "your_email_password"

        yag = yagmail.SMTP(user = email, 
                           password = password,
                           host='smtp.qq.com',
                           port=465,
                           smtp_ssl=True)

        # 邮件标题
        subject = f"{self.yagtitle}"
        print(subject)
        # 收件人邮箱 - TODO: 请替换为实际收件人邮箱地址
        to = ["recipient1@example.com", 
              "recipient2@example.com" 
              ]
        # 邮件内容
        contents = self.Ai()
        print(f"邮件内容:\n{contents}")

        # 发送邮件
        try:
            print("正在发送邮件")
            yag.send(to=to, subject=subject, contents=contents)
            print(f"邮件已成功发送")
        except Exception as e:
            print(f"发送邮件时出错: {e}")
        finally:
            # 关闭连接
            yag.close()
if __name__ == "__main__":
    a = Spider()
    a.spd()