from flask import *
from database import *

admin=Blueprint('admin',__name__)

@admin.route('/admin_home')
def admin_home():
	
	return render_template('admin_home.html')

@admin.route('/admin_view_serviceprovider', methods=['get','post'])
def admin_view_serviceprovider():
	data={}

	if 'action' in request.args:
		action=request.args['action']
		log_id=request.args['log_id']
	else:
		action=None

	if action=='accept':
		q="UPDATE `login` SET `user_type`='service' WHERE `login_id`='%s'"%(log_id)
		update(q)
		flash('success')

	if action=='reject':
		q="UPDATE `login` SET `user_type`='rejected' WHERE `login_id`='%s'"%(log_id)
		update(q)
		flash("Rejected")


	q="SELECT * from worker inner join login  using(login_id)"
	res=select(q)
	data['view']=res
	
	return render_template('admin_view_serviceprovider.html',data=data)


@admin.route('/admin_send_complaint_reply',methods=['get','post'])
def admin_send_complaint_reply():
	data={}

	q="SELECT * from complaint inner join user using(user_id)"
	print(q)
	res=select(q)
	data['view']=res

	j=0
	for i in range(1,len(res)+1):
		print('submit'+str(i))
		if 'submit'+str(i) in request.form:
			reply=request.form['reply'+str(i)]
			print(reply)
			print(j)
			print(res[j]['complaint_id'])
			q="update `complaint` set `reply`='%s' , `date`=curdate() where `complaint_id`='%s'"%(reply,res[j]['complaint_id'])
			print(q)
			update(q)
			flash("Reply send successfully")
			return redirect(url_for('admin.admin_send_complaint_reply')) 	
		j=j+1

	return render_template('admin_send_complaint_reply.html',data=data)

@admin.route('/admin_view_job_details',methods=['get','post'])
def admin_view_job_details():
	data={}

	if 'action' in request.args:
		action=request.args['action']
		id=request.args['workerid']
	else:
		action=None

	if action=='click':
		q="SELECT * FROM `job` inner join `workhours` using(`job_id`) inner join images using(`job_id`) where serviceprovider_id='%s'"%(id)
		print(q)
		res=select(q)
		data['view']=res
	
	return render_template('admin_view_job_details.html',data=data)

@admin.route('/admin_view_working_hours',methods=['get','post'])
def admin_view_working_hours():
	data={}
	job_id=request.args['job_id']

	q=" SELECT * FROM `workhours` WHERE job_id='%s'"%(job_id)
	res=select(q)
	data['view']=res
	
	return render_template('admin_view_working_hours.html',data=data)
@admin.route('/admin_view_users',methods=['get','post'])
def admin_view_users():
	data={}

	q="SELECT * from user"
	res=select(q)
	data['view']=res

	return render_template('admin_view_users.html',data=data)
