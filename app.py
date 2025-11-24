from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)  # 用于消息闪现

# 首页
@app.route('/')
def index():
    return render_template('index.html')

# 产品页
@app.route('/products')
def products():
    return render_template('products.html')

# 联系我们（支持 GET 显示表单，POST 处理提交）
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # TODO: 这里可以集成邮件发送、保存数据库、或调用 Formspree
        # 为简化，我们只打印到控制台（实际部署时建议用邮件或第三方服务）
        print(f"收到留言：{name} ({email}) - {message}")
        
        flash('感谢您的留言！我们会尽快回复。', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)