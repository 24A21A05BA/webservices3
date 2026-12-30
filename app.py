flask import Flask
app = Flask(__name__) 
@afrom p.route('/') 
def hopme():   
    return "Welcome to Cloud Computing" 
if __name__ == '__main__':   
    app.run(host='0.0.0.0', port=5000) 
