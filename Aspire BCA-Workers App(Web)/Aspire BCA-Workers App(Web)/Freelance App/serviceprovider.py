from flask import *
from database import *
import uuid

serviceprovider=Blueprint('serviceprovider',__name__)

@serviceprovider.route('/serviceprovider_home')
def serviceprovider_home():
	
	return render_template('serviceprovider_home.html')

# @serviceprovider.route('/serviceprovider_profile',methods=['get','post'])
# def serv_profile():
# 	data={}
# 	q="SELECT * from worker where login_id='%s'"%(session['log_id'])
# 	res=select(q)  
# 	data['view']=res 
# 	if 'action' in request.args:
# 		edit=request.args['action']

# 	else:
# 		edit=None

# 	if edit == 'edit_profile':
# 		q1="SELECT * from worker where login_id='%s'"%(session['log_id'])
# 		data['up']=select(q1)
  
# 	if 'update' in request.form:
# 		firstname=request.form['fname']
# 		lastname=request.form['lname']
# 		place=request.form['place']
# 		phone=request.form['phone']
# 		email=request.form['mail']
  
# 		abc="update worker set firstname='%s',lastname='%s',place='%s',phone='%s',email='%s' where login_id='%s'"%(firstname,lastname,place,phone,email,session['log_id'])
# 		update(abc)

# 		return '''<script>alert("updated successfully");window.location="serviceprovider_profile"</script>'''
  
		
# 	return render_template('serviceprovider_profile.html',data=data)

@serviceprovider.route('/service_upprof',methods=['get','post'])
def worker_profile():
    	
	data={}
	if "action" in request.args:
		action=request.args['action']

	else:
		action=None

	if action=='update':
		qss="select * from user where serviceprovider_id='%s'"%(session['srv_id'])
		data['view']=select(qss)

	if "submit" in request.form:
 
		fna=request.form['fname']
		lna=request.form['lname']
		pla=request.form['place']
		pho=request.form['phone']
		em=request.form['mail']

		qus="update worker set firstname='%s',lastname='%s',place='%s',phone='%s',email='%s' where login_id='%s'"%(fna,lna,pla,pho,em,session['log_id'])
		update(qus)
		return redirect(url_for('serviceprovider.worker_profile'))

	qstud="SELECT * FROM `worker` where login_id='%s'"%(session['log_id'])  
	data['view']=select(qstud)
  
	return render_template('serviceprovider_profile.html',data=data)


@serviceprovider.route('/serviceprovider_manage_jobdetails',methods=['get','post'])
def serviceprovider_manage_jobdetails():
    	
	data={}

	if 'submit' in request.form:
		job=request.form['job']
		details=request.form['details']

		q="INSERT INTO `job` VALUES(NULL,'%s','%s','%s')"%(session['srv_id'],job,details)
		insert(q)

	if 'action' in request.args:
		action=request.args['action']
		job_id=request.args['jid']
	
	else:
		action=None

	if action=='delete':
		q="delete from job where job_id='%s'"%(job_id)
		delete(q)
		return redirect(url_for('serviceprovider.serviceprovider_manage_jobdetails'))

	if action=='update':
		q="SELECT * from job WHERE job_id='%s'"%(job_id)
		res=select(q)
		data['up']=res

	if 'update' in request.form:
		job=request.form['job']
		details=request.form['details']
		q="UPDATE `job` SET `job` ='%s' ,`details`='%s' WHERE `job_id`='%s'"%(job,details,job_id)
		update(q)
		return redirect(url_for('serviceprovider.serviceprovider_manage_jobdetails'))

	q="SELECT * from job where serviceprovider_id='%s'"%(session['srv_id'])
	data['view']=select(q)

	return render_template('serviceprovider_manage_jobdetails.html',data=data)

@serviceprovider.route('/serviceprovider_add_images',methods=['get','post'])
def serviceprovider_add_images():
    	
	data={}
	job_id=request.args['jid']
	data['id']=job_id

	if 'submit' in request.form:
		image=request.files['image']
		path="static/"+str(uuid.uuid4())+image.filename
		image.save(path)

		q="INSERT INTO `images` VALUES(NULL,'%s','%s')"%(job_id,path)
		insert(q)
		return redirect(url_for('serviceprovider.serviceprovider_add_images',jid=job_id))
	
	if 'action' in request.args:
		action=request.args['action']
		img_id=request.args['img_id']
		
	else:
		action=None

	if action=='delete':
		q="delete from images where image_id='%s'"%(img_id)
		delete(q)
		return redirect(url_for('serviceprovider.serviceprovider_add_images',jid=job_id))
	
	q="SELECT * from images inner join job using(job_id) WHERE job_id='%s'"%(job_id)
	res=select(q)
	data['view']=res
	
	return render_template('serviceprovider_add_images.html',data=data,)

# @serviceprovider.route('/serviceprovider_add_remun',methods=['get','post'])
# def serviceprovider_add_remun():
# 	data={}
# 	job_id=request.args['jid']
# 	data['id']=job_id
    
# 	if 'submit' in request.form:
# 		amount=request.form['amount']
# 		q="INSERT INTO `remunration` VALUES(NULL,'%s','%s','%s',CURDATE())"%(job_id,session['srv_id'],amount)
# 		insert(q)
# 		return redirect(url_for('serviceprovider.serviceprovider_add_remun',jid=job_id))
		
# 	if 'action' in request.args:
# 		action=request.args['action']
# 		rem_id=request.args['rem_id']
# 	else:
# 		action=None

# 	if action=='delete':
# 		q="delete from remunration where remunration_id='%s'"%(rem_id)
# 		delete(q)
# 		return redirect(url_for('serviceprovider.serviceprovider_add_remun',jid=job_id))
    
# 	q="SELECT * from remunration where job_id=%s"%(job_id)
# 	res=select(q)
# 	data['view']=res

# 	return render_template('serviceprovider_add_remun.html', data=data)

@serviceprovider.route('/serviceprovider_manage_hour',methods=['get','post'])
def serviceprovider_manage_hour():
	data={}
	job_id=request.args['jid']
	if 'submit' in request.form:
		ftime=request.form['ftime']
		ttime=request.form['ttime']
		q="INSERT INTO `workhours` VALUES(NULL,'%s','%s','%s')"%(job_id,ftime,ttime)
		print(q)
		insert(q)

	q="SELECT * FROM `workhours` WHERE `job_id`='%s'"%(job_id)
	res=select(q)
	data['view']=res

	return render_template('serviceprovider_manage_hour.html',data=data)

@serviceprovider.route('/serviceprovider_view_ratings', methods=['get','post'])
def serviceprovider_view_ratings():	
	data={}
	id=request.args['jid']
	q="SELECT * FROM `user` inner join `rating` using(user_id) inner join `job` using(`job_id`) where `job_id`='%s'"%(id)
	res=select(q)
	data['view']=res
	return render_template('serviceprovider_view_ratings.html',data=data)
  
@serviceprovider.route('/serviceprovider_working_location',methods=['get','post'])
def serviceprovider_working_location():
	data={}
	if 'submit' in request.form:
		lat=request.form['lat']
		lon=request.form['lon']

		q="INSERT INTO `availablelocation` VALUES(NULL,'%s','%s','%s')"%(session['srv_id'],lat,lon)
		insert(q)

	q="SELECT * FROM `availablelocation` WHERE `serviceprovider_id`='%s'"%(session['srv_id'])
	res=select(q)
	data['view']=res

	return render_template('serviceprovider_working_location.html',data=data)

@serviceprovider.route('serviceprovider_viewreq', methods=['get','post'])
def serviceprovider_viewreq():
   
	data={}
	if 'submit' in request.form:
		search1=request.form['search']
		qry = "SELECT DISTINCT request.*,user.firstname, user.lastname FROM request INNER JOIN user USING(user_id) WHERE serviceprovider_id='%s' and `status` LIKE '%s' ORDER BY date DESC" %(session['srv_id'],search1)
		res=select(qry)
		data['view']=res

	if 'action' in request.args:
		action=request.args['action']
		id=request.args['rid']
	else:
		action=None
        
	if action=='accept':
		qr1="update request set status='Accepted' where request_id='%s'"%(id)
		update(qr1)
		flash("Accepted")
		return redirect(url_for("serviceprovider.serviceprovider_viewreq"))
	if action=='reject':
		qr2="update request set status='Rejected' where request_id='%s'"%(id)
		update(qr2)
		flash("Rejected")
		return redirect(url_for("serviceprovider.serviceprovider_viewreq"))
        
	return render_template('serviceprovider_viewreq.html',data=data)

@serviceprovider.route('/schat', methods=['get', 'post'])
def schat():
	data = {}
	id = request.args['rid']
	cname = request.args['cname']
	data['cname']=cname
	f = "SELECT * FROM chat WHERE sender_id='%s' AND receiver_id='%s' UNION SELECT * FROM chat WHERE sender_id='%s' AND receiver_id='%s' ORDER BY date_time" % (session['srv_id'], id, id, session['srv_id'])
	rg = select(f)

	data['rg'] = rg
	d = "select * from worker where serviceprovider_id='%s' " % (session['srv_id'])
	tt = select(d)
	if tt:
		data['name'] = tt
		name = data['name'][0]['firstname']
	if 'submit' in request.form:
		chat = request.form['msg']
		id = request.args['rid']

		a = "insert into chat values(null,'%s','worker','%s','user','%s',now())" % (session['srv_id'], id, chat)
		insert(a)
		return f'''<script>alert('success');window.location="/serviceprovider/schat?rid={escape(id)}&cname={escape(cname)}"</script>'''
	return render_template("chat.html", data=data, name=name)



@serviceprovider.route('/serviceviewpay', methods=['get','post'])
def serviceprovider_view_pay():	
	data={}
	id=request.args['rid']
	q="SELECT * FROM worker inner join `payment` using(serviceprovider_id)inner join user using(user_id)inner join `request` using(request_id) where worker.serviceprovider_id='%s' and payment.request_id='%s'"%(session['srv_id'],id)
	res=select(q)
	data['pay']=res
	return render_template('serviceprovider_viewpayment.html',data=data)
