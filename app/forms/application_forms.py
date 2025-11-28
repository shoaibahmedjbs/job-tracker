from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DateField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, URL


class ApplicationForm(FlaskForm):
    company = StringField('Company', validators=[DataRequired(), Length(max=100)])
    position = StringField('Position', validators=[DataRequired(), Length(max=100)])
    status = SelectField('Status', choices=[
        ('Saved', 'Saved'),
        ('Applied', 'Applied'),
        ('Interview', 'Interview'),
        ('Offer', 'Offer'),
        ('Rejected', 'Rejected')
    ], default='Saved')
    applied_date = DateField('Applied Date', validators=[Optional()])
    salary = StringField('Salary', validators=[Optional(), Length(max=50)])
    location = StringField('Location', validators=[Optional(), Length(max=100)])
    job_url = StringField('Job URL', validators=[Optional(), Length(max=500)])
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save Application')
