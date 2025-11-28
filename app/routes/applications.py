import io
import csv
from flask import Blueprint, render_template, redirect, url_for, flash, request, Response
from flask_login import login_required, current_user
from app import db
from app.models import JobApplication
from app.forms import ApplicationForm

applications_bp = Blueprint('applications', __name__, url_prefix='/applications')


@applications_bp.route('/')
@login_required
def list_applications():
    # Get filter and sort parameters
    status_filter = request.args.get('status', '')
    search_query = request.args.get('search', '')
    sort_by = request.args.get('sort', 'created_at')
    sort_order = request.args.get('order', 'desc')
    
    # Base query
    query = JobApplication.query.filter_by(user_id=current_user.id)
    
    # Apply status filter
    if status_filter:
        query = query.filter_by(status=status_filter)
    
    # Apply search filter
    if search_query:
        search_term = f'%{search_query}%'
        query = query.filter(
            (JobApplication.company.ilike(search_term)) |
            (JobApplication.position.ilike(search_term)) |
            (JobApplication.location.ilike(search_term))
        )
    
    # Apply sorting
    sort_column = getattr(JobApplication, sort_by, JobApplication.created_at)
    if sort_order == 'asc':
        query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(sort_column.desc())
    
    applications = query.all()
    
    return render_template('applications/list.html', 
                         applications=applications,
                         status_filter=status_filter,
                         search_query=search_query,
                         sort_by=sort_by,
                         sort_order=sort_order)


@applications_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_application():
    form = ApplicationForm()
    
    if form.validate_on_submit():
        application = JobApplication(
            user_id=current_user.id,
            company=form.company.data,
            position=form.position.data,
            status=form.status.data,
            applied_date=form.applied_date.data,
            salary=form.salary.data,
            location=form.location.data,
            job_url=form.job_url.data,
            notes=form.notes.data
        )
        db.session.add(application)
        db.session.commit()
        
        flash(f'Application for {application.position} at {application.company} added!', 'success')
        return redirect(url_for('applications.list_applications'))
    
    return render_template('applications/add.html', form=form)


@applications_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_application(id):
    application = JobApplication.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    form = ApplicationForm(obj=application)
    
    if form.validate_on_submit():
        application.company = form.company.data
        application.position = form.position.data
        application.status = form.status.data
        application.applied_date = form.applied_date.data
        application.salary = form.salary.data
        application.location = form.location.data
        application.job_url = form.job_url.data
        application.notes = form.notes.data
        
        db.session.commit()
        
        flash('Application updated successfully!', 'success')
        return redirect(url_for('applications.list_applications'))
    
    return render_template('applications/edit.html', form=form, application=application)


@applications_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_application(id):
    application = JobApplication.query.filter_by(id=id, user_id=current_user.id).first_or_404()
    
    company = application.company
    position = application.position
    
    db.session.delete(application)
    db.session.commit()
    
    flash(f'Application for {position} at {company} deleted.', 'info')
    return redirect(url_for('applications.list_applications'))


@applications_bp.route('/export')
@login_required
def export_csv():
    applications = JobApplication.query.filter_by(user_id=current_user.id)\
        .order_by(JobApplication.created_at.desc()).all()
    
    # Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Header row
    writer.writerow(['Company', 'Position', 'Status', 'Applied Date', 'Salary', 'Location', 'URL', 'Notes', 'Created At'])
    
    # Data rows
    for app in applications:
        writer.writerow([
            app.company,
            app.position,
            app.status,
            app.applied_date.strftime('%Y-%m-%d') if app.applied_date else '',
            app.salary or '',
            app.location or '',
            app.job_url or '',
            app.notes or '',
            app.created_at.strftime('%Y-%m-%d %H:%M:%S')
        ])
    
    # Return as downloadable file
    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment;filename=job_applications.csv'}
    )
