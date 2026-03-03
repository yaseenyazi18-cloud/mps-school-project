"""
URL configuration for student_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from tkinter.font import names

from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from .import views, Hod_views, Staff_Views, Students_views




urlpatterns = [
    path('admin/', admin.site.urls),
    path('base/', views.BASE, name='base'),

    # Loging path
    path('', views.LOGIN, name='login'),
    path('doLogin', views.doLogin, name='doLogin'),
    path('doLogout', views.doLogout, name='logout'),

    # Profile Update
    path('Profile', views.PROFILE, name='profile'),
    path('Profile/update', views.PROFILE_UPDATE, name='Profile_update'),


    # this is Hod panel Url
    path('Hod/Home', Hod_views.HOME, name='hod_home'),
    path('Hod/Student/Add', Hod_views.ADD_STUDENT, name='add_student'),
    path('Hod/Student/view', Hod_views.VIEW_STUDENT, name='view_student'),
    path('Hod/Student/Edit/<str:id>', Hod_views.EDIT_STUDENT, name='edit_student'),
    path('Hod/Student/Update', Hod_views.UPDATE_STUDENT, name='update_student'),
    path('Hod/Student/Delete/<str:admin>', Hod_views.DELETE_STUDENT, name='delete_student'),


    path('Hod/Staff/Add', Hod_views.ADD_STAFF, name='add_staff'),
    path('Hod/Staff/view', Hod_views.VIEW_STAFF, name='view_staff'),
    path('Hod/Staff/Edit/<str:id>', Hod_views.EDIT_STAFF, name='edit_staff'),
    path('Hod/Staff/Update', Hod_views.UPDATE_STAFF, name='update_staff'),
    path('Hod/Staff/Delete/<str:admin>', Hod_views.DELETE_STAFF, name='delete_staff'),



    path('Hod/Course/Add', Hod_views.ADD_COURSE, name='add_course'),
    path('Hod/Course/view', Hod_views.VIEW_COURSE, name='view_course'),
    path('Hod/Course/Edit/<str:id>', Hod_views.EDIT_COURSE, name='edit_course'),
    path('Hod/Course/Update', Hod_views.UPDATE_COURSE, name='update_course'),
    path('Hod/Course/Delete/<str:id>', Hod_views.DELETE_COURSE, name='delete_course'),

    path('Hod/Subject/Add', Hod_views.ADD_SUBJECT, name='add_subject'),
    path('Hod/Subject/view', Hod_views.VIEW_SUBJECT, name='view_subject'),
    path('Hod/Subject/Edit/<str:id>', Hod_views.EDIT_SUBJECT, name='edit_subject'),
    path('Hod/Subject/Update', Hod_views.UPDATE_SUBJECT, name='update_subject'),
    path('Hod/Subject/Delete/<str:id>', Hod_views.DELETE_SUBJECT, name='delete_subject'),

    path('Hod/Session/Add', Hod_views.ADD_SESSION, name='add_session'),
    path('Hod/Session/view', Hod_views.VIEW_SESSION, name='view_session'),
    path('Hod/Session/Edit/<str:id>', Hod_views.EDIT_SESSION, name='edit_session'),
    path('Hod/Session/Update', Hod_views.UPDATE_SESSION, name='update_session'),
    path('Hod/Session/Delete/<str:id>', Hod_views.DELETE_SESSION, name='delete_session'),

    path('Hod/Staff/Send_Notification', Hod_views.STAFF_SEND_NOTIFICATION, name='staff_send_notification'),
    path('Hod/Staff/Save_Notification', Hod_views.SAVE_STAFF_NOTIFICATION,
                       name='save_staff_notification'),


    path('Hod/Student/Send_Notification', Hod_views.STUDENT_SEND_NOTIFICATION,
                       name='student_send_notification'),
    path('Hod/Student/Save_Notification', Hod_views.STUDENT_SAVE_NOTIFICATION,
                       name='student_save_notification'),



    path('Hod/Staff/Leave_view', Hod_views.STAFF_LEAVE_VIEW,
                       name='staff_leave_view'),
    path('Hod/Staff/Approve_Leave/<str:id>', Hod_views.STAFF_APPROVE_LEAVE,
                       name='staff_approve_leave'),
    path('Hod/Staff/Disapprove_Leave/<str:id>', Hod_views.STAFF_DISAPPROVE_LEAVE,
                       name='staff_disapprove_leave'),
    path('Hod/Staff/Feedback', Hod_views.STAFF_FEEDBACK,
                       name='staff_feedback_reply'),
    path('Hod/Staff/Feedback/Save', Hod_views.STAFF_FEEDBACK_SAVE,
                       name='staff_feedback_reply_save'),

    path('Hod/Student/Feedback', Hod_views.STUDENT_FEEDBACK,
                       name='get_student_feedback'),
    path('Hod/Student/Feedback/reply/save', Hod_views.REPLY_STUDENT_FEEDBACK,
                       name='reply_student_feedback'),





                  # This Is Staff Urls
    path('Staff/Home',Staff_Views.HOME, name='staff_home'),


    path('Staff/Notifications', Staff_Views.NOTIFICATIONS, name='notifications'),
    path('Staff/mark_as_done/<str:status>', Staff_Views.STAFF_NOTIFICATION_MARK_AS_DONE, name='staff_notification_as_done'),

    path('Staff/Apply_leave', Staff_Views.STAFF_APPLY_LEAVE, name='staff_apply_leave'),
    path('Staff/Apply_leave_save', Staff_Views.STAFF_APPLY_LEAVE_SAVE, name='staff_apply_leave_save'),


    path('Staff/Feedback', Staff_Views.STAFF_FEEDBACK, name='staff_feedback'),
    path('Staff/Feedback/Save', Staff_Views.STAFF_FEEDBACK_SAVE, name='staff_feedback_save'),


    # student urls
    path('Student/Home', Students_views.HOME, name='student_home'),
    path('Student/Notifications', Students_views.STUDENT_NOTIFICATION, name='student_notification'),
    path('Student/mark_as_done/<str:status>', Students_views.STUDENT_NOTIFICATION_MARK_AS_DONE,
                       name='student_notification_mark_as_done'),

    path('Student/Feedback',Students_views.STUDENT_FEEDBACK, name='student_feedback'),
    path('Student/Feedback/Save', Students_views.STUDENT_FEEDBACK_SAVE, name='student_feedback_save'),

              ] + static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
