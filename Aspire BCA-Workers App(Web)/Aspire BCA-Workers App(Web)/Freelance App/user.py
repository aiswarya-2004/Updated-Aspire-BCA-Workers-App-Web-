from flask import *
from database import *
import uuid
from translatetoanylang import *

user=Blueprint('user',__name__)  

@user.route('/user_home')
def us_home():
	
	return render_template('user_home.html')

@user.route('userviewjob',methods=['get','post'])
def userviewjob():
    	
	data={} 	
	q="SELECT * FROM job"
	data['view']=select(q) 

	if 'submit' in request.form:
		search_term = request.form['se']
		qry = f"SELECT * FROM job INNER JOIN rating USING(job_id) WHERE job LIKE '%{search_term}%' ORDER BY rating DESC"
		res = select(qry)
		data['view1'] = res
      
	return render_template('userview_job.html',data=data)

@user.route('userviewservice', methods=['get', 'post'])
def userview():
    data = {}
    id = request.args['jid']
    q = "SELECT * from `job` inner join `worker` using(`serviceprovider_id`) where `job`='%s'" % (id)
    data['view'] = select(q)
   
    return render_template('userview_serviceprovider.html', data=data)

@user.route('userviewloc',methods=['get','post'])
def userviewloc():
    	
	data={}
	id=request.args['srv_id']
	q="SELECT * FROM `availablelocation` INNER JOIN `worker` USING(`serviceprovider_id`) where serviceprovider_id='%s'"%(id)
	data['view']=select(q)

	return render_template('userview_loc.html',data=data)

@user.route('userviewimg',methods=['get','post'])
def userviewimage():
    	
	data={}
	id=request.args['jid']
	q="SELECT * FROM `images` where job_id='%s'"%(id)
	data['view']=select(q)

	return render_template('userview_img.html',data=data)

			

@user.route('userviewwrkhr',methods=['get','post'])
def userviewwrk():
    	
	data={}
	id=request.args['jid']
	q="SELECT * FROM `workhours` where job_id='%s'"%(id)
	data['view']=select(q)

	return render_template('userview_wrkhrs.html',data=data)

@user.route('send_complaint',methods=['post','get'])
def secomp():
    	
	data={}
	if "submit" in request.form:
		comp=request.form['com']
		qr="select * from user where login_id='%s'"%(session['log_id'])
		res=select(qr)
		qp="insert into complaint values(null,'%s','%s','%s',now())"%(res[0]['user_id'],comp,'pending')
		insert(qp)

	qr1="select * from user where login_id='%s'"%(session['log_id'])
	res1=select(qr1)
	qes="select * from `complaint` where user_id='%s'"%(session['uid'])
	data['view']=select(qes)  

	return render_template('usersendcomp.html',data=data)

@user.route('send_request', methods=['post', 'get'])
def sereq():
	data = {}
	sid = request.args['srv_id']
	if "submit" in request.form:
		requ = request.form['req']
		qp = "insert into request values(null,'%s','%s','%s',now(),'Pending')" % (session['uid'],sid,requ)
		insert(qp)
	qes = "select * from `request` inner join user using(user_id) where user_id='%s'"%(id)
	data['view'] = select(qes)
	return render_template('user_sendreq.html', data=data)

@user.route('userviewworkers',methods=['get','post'])
def userviewworker():
    	
	data={}
	id=request.args['wid']
	q="SELECT * FROM `worker` where serviceprovider_id='%s'"%(id)
	data['view']=select(q)

	return render_template('userview_worker.html',data=data)

@user.route("/user_rating", methods=['get', 'post'])
def user_rate():
    	
	data = {}
	id=request.args['jid'] 
	if 'submit' in request.form:      
		rate = request.form['rat']     
		q = "INSERT INTO `rating`(`rating_id`,`user_id`,`job_id`,`rating`,`date`)VALUES(NULL,'%s','%s','%s',now())"%(session['uid'],id,rate)
		insert(q)

		return redirect(url_for('user.userviewjob'))
	return render_template("user_add_rating.html", data=data)

@user.route('/chat', methods=['get', 'post'])
def chat():
	data = {}
	id = request.args['rid']
	sname=request.args['sname']
	data['sname']=sname
	f = "SELECT * FROM chat WHERE sender_id='%s' AND receiver_id='%s' UNION SELECT * FROM chat WHERE sender_id='%s' AND receiver_id='%s' ORDER BY date_time" % (session['uid'], id, id, session['uid'])
	rg = select(f)

	data['rg'] = rg
	d = "select * from user where user_id='%s' " % (session['uid'])
	tt = select(d)
	if tt:
		data['name'] = tt
		name = data['name'][0]['firstname']
	if 'submit' in request.form:
		chat = request.form['msg']
		id = request.args['rid']

		a = "insert into chat values(null,'%s','user','%s','worker','%s',now())" % (session['uid'], id, chat)
		insert(a)
		return f'''<script>alert('success');window.location="/user/chat?rid={escape(id)}&sname={escape(sname)}"</script>'''
	return render_template("ronochat.html", data=data, name=name)

@user.route("/userviewreq", methods=['get', 'post'])
def userviewreq():
		
	data = {}
	if 'submit' in request.form:
		search1=request.form['search']
		qry = "SELECT DISTINCT request.*,worker.firstname, worker.lastname FROM request INNER JOIN worker USING(serviceprovider_id) WHERE user_id='%s' and `status` LIKE '%s' ORDER BY date DESC" %(session['uid'],search1)
		res=select(qry)
		data['se']=res

		
	return render_template("userview_req.html", data=data)


@user.route("/payment", methods=['get', 'post'])
def pay():
    	
	data = {}
	wid = request.args['sid']
	req=request.args['rid']
	if 'Sub' in request.form:
		amt=request.form['amount']       
		q = "INSERT INTO `payment`(`payment_id`,`user_id`,`serviceprovider_id`,`amount`,`pstatus`,`request_id`,`pdate`)VALUES(NULL,'%s','%s','%s','Paid','%s',curdate())"%(session['uid'],wid,amt,req)
		insert(q)
		flash('Paid Successfully!!!')
		return redirect(url_for('user.userviewreq'))
	return render_template("userpayment.html", data=data)
