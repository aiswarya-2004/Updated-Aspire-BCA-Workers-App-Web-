from flask import *
from database import *

public=Blueprint('public',__name__)

@public.route('/')
def home():
	
	return render_template('home.html')

@public.route('/login',methods=['get','post'])
def login():
	if 'submit' in request.form:
		username=request.form['username']
		password=request.form['password']
		q="SELECT * FROM login WHERE `username`='%s' AND `password`='%s' "%(username,password)
		res=select(q)

		if res:
            
			session['log_id']=res[0]['login_id']
            
			if res[0]['user_type']=="admin":
				return redirect(url_for('admin.admin_home'))
			elif res[0]['user_type']=="user":
				q="SELECT * from user WHERE login_id='%s'"%(session['log_id'])
				res1=select(q)
				if res1:
    		
					session['uid']=res1[0]['user_id']
					print("/////////////",session['uid'])
				return redirect(url_for('user.us_home'))
			elif res[0]['user_type']=="service":
				q="select * from worker where login_id='%s'"%(session['log_id'])
				res=select(q)
				if res:
					session['srv_id']=res[0]['serviceprovider_id']                   
				return redirect(url_for('serviceprovider.serviceprovider_home'))
	return render_template('login.html')
		
@public.route('/serviceprovider_reg',methods=['get','post'])
def serviceprovider_reg():
	if 'submit' in request.form:
		username=request.form['username']
		password=request.form['password']
		firstname=request.form['firstname']
		lastname=request.form['lastname']
		place=request.form['place']
		phone=request.form['phone']
		email=request.form['email']

		q="INSERT INTO login VALUES(NULL,'%s','%s','pending')"%(username,password)
		res=insert(q)

		q="INSERT INTO `worker` VALUES(NULL,'%s','%s','%s','%s','%s','%s')"%(res,firstname,lastname,place,phone,email)
		insert(q)
	return render_template('serviceprovider_reg.html')

@public.route('/user_reg',methods=['get','post'])
def user_reg():    
    	
	if 'submit' in request.form:
		username=request.form['username']
		password=request.form['password']
		firstname=request.form['firstname']
		lastname=request.form['lastname']
		place=request.form['place']
		phone=request.form['phone']
		email=request.form['email']

		q="INSERT INTO login VALUES(NULL,'%s','%s','user')"%(username,password)
		res=insert(q)

		q="INSERT INTO `user` VALUES(NULL,'%s','%s','%s','%s','%s','%s')"%(res,firstname,lastname,place,phone,email)
		insert(q)

	return render_template('user_reg.html')

