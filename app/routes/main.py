from flask import Blueprint, render_template, redirect, url_for, jsonify
from flask_login import login_required, current_user
from sqlalchemy import func
from datetime import datetime, timedelta
from app.models import JobApplication

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))


@main_bp.route('/dashboard')
@login_required
def dashboard():
    # Get all applications for current user
    applications = JobApplication.query.filter_by(user_id=current_user.id)
    
    # Total count
    total_count = applications.count()
    
    # Count by status
    status_counts = {
        'Applied': applications.filter_by(status='Applied').count(),
        'Interview': applications.filter_by(status='Interview').count(),
        'Offer': applications.filter_by(status='Offer').count(),
        'Rejected': applications.filter_by(status='Rejected').count(),
        'Saved': applications.filter_by(status='Saved').count()
    }
    
    # Recent applications (last 5)
    recent_applications = JobApplication.query.filter_by(user_id=current_user.id)\
        .order_by(JobApplication.created_at.desc()).limit(5).all()
    
    # Chart data (for pie chart)
    chart_labels = list(status_counts.keys())
    chart_data = list(status_counts.values())
    chart_colors = ['#3B82F6', '#F59E0B', '#10B981', '#EF4444', '#6B7280']
    
    return render_template('dashboard.html',
                         total_count=total_count,
                         status_counts=status_counts,
                         recent_applications=recent_applications,
                         chart_labels=chart_labels,
                         chart_data=chart_data,
                         chart_colors=chart_colors)
