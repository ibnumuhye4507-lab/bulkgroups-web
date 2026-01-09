from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)
# --- ያንተ የቴሌግራም መረጃ ---
BOT_TOKEN = "8587174675:AAG7lOitBEBcR4J9DrqAmeMk0iWgjx1kJl0"
MY_CHAT_ID = "1261641599" # ይሄው በትክክል ተስተካክሏል

# የድረ-ገጹ ዲዛይን (HTML) በአማርኛ
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="am">
<head>
    <meta charset="UTF-8">
    <title>Bulk Groups መሸጫ እና መግዣ</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f2f5; text-align: center; padding: 20px; }
        .main-container { background: white; max-width: 500px; margin: auto; padding: 30px; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        h1 { color: #0088cc; }
        .form-group { margin-bottom: 15px; text-align: right; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input, select { width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 8px; box-sizing: border-box; }
        button { background-color: #0088cc; color: white; border: none; padding: 15px; width: 100%; border-radius: 8px; font-size: 16px; cursor: pointer; transition: 0.3s; }
        button:hover { background-color: #006699; }
        .footer { margin-top: 20px; font-size: 14px; color: #666; }
    </style>
</head>
<body>
    <div class="main-container">
        <h1>🚀 Bulk Groups Trading</h1>
        <p>የቆዩ የቴሌግራም ግሩፖችን ለመሸጥ መረጃውን ይሙሉ</p>
        <hr>
        <form method="POST" action="/submit">
            <div class="form-group">
                <input type="text" name="link" placeholder="የግሩፑ ሊንክ (ለምሳሌ t.me/abc)" required>
            </div>
            <div class="form-group">
                <select name="year">
                    <option value="2015-2017">የተፈጠረበት ዓመት: 2015 - 2017</option>
                    <option value="2018-2020">የተፈጠረበት ዓመት: 2018 - 2020</option>
                    <option value="2021-2025">የተፈጠረበት ዓመት: 2021 - 2025</option>
                </select>
            </div>
            <div class="form-group">
                <input type="text" name="contact" placeholder="ያንተ የቴሌግራም ዩዘርኔም (Username)" required>
            </div>
            <button type="submit">ለመሸጥ መረጃውን ላክ</button>
        </form>
        <div class="footer">
            <p>ኦፊሴላዊ ቻናል: @BulkGroupsTradingCenter</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/submit', methods=['POST'])
def submit():
    group_link = request.form.get('link')
    group_year = request.form.get('year')
    user_contact = request.form.get('contact')
    
    # መረጃውን ወደ አንተ ቴሌግራም የሚልክ መልዕክት
    telegram_msg = (
        "🔔 **አዲስ የሽያጭ ጥያቄ መጥቷል!**\n\n"
        f"🔗 የግሩፕ ሊንክ: {group_link}\n"
        f"📅 ዓመተ ምህረት: {group_year}\n"
        f"👤 ሻጭ: {user_contact}"
    )
    
    # ቴሌግራም ኤፒአይ (API) በመጠቀም መላክ
    send_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": MY_CHAT_ID, "text": telegram_msg, "parse_mode": "Markdown"}
    
    try:
        requests.post(send_url, data=data)
        return """
        <div style="text-align:center; padding:50px; font-family:sans-serif;">
            <h1 style="color:green;">በተሳካ ሁኔታ ተልኳል!</h1>
            <p>መረጃውን መርምረን በቴሌግራም እናገኝዎታለን።</p>
            <a href="/" style="color:#0088cc; text-decoration:none;">ወደ ዋናው ገጽ ተመለስ</a>
        </div>
        """
    except Exception as e:
        return f"ስህተት ተፈጥሯል: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)