from flask import *
from public import public
from admin import admin 
from serviceprovider import serviceprovider
from user import user
   
app=Flask(__name__)

app.secret_key='abc'
app.register_blueprint(public)
app.register_blueprint(admin,url_prefix='/admin')
app.register_blueprint(serviceprovider,url_prefix='/serviceprovider')
app.register_blueprint(user,url_prefix='/user') 

app.run(debug=True, port=5536, host="0.0.0.0")
