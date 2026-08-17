from django.urls import path

from . import views


app_name = 'reservation_app'


urlpatterns = [

    # CUSTOMER

    path(
        'customers/',
        views.CustomerListView.as_view(),
        name='customer_list'
    ),

    path(
        'customers/<int:pk>/',
        views.CustomerDetailView.as_view(),
        name='customer_detail'
    ),

    path(
        'customers/add/',
        views.CustomerCreateView.as_view(),
        name='customer_create'
    ),

    path(
        'customers/<int:pk>/edit/',
        views.CustomerUpdateView.as_view(),
        name='customer_update'
    ),

    path(
        'customers/<int:pk>/delete/',
        views.CustomerDeleteView.as_view(),
        name='customer_delete'
    ),


    # TABLE CATEGORY

    path(
        'table-categories/',
        views.TableCategoryListView.as_view(),
        name='tablecategory_list'
    ),

    path(
        'table-categories/<int:pk>/',
        views.TableCategoryDetailView.as_view(),
        name='tablecategory_detail'
    ),

    path(
        'table-categories/add/',
        views.TableCategoryCreateView.as_view(),
        name='tablecategory_create'
    ),

    path(
        'table-categories/<int:pk>/edit/',
        views.TableCategoryUpdateView.as_view(),
        name='tablecategory_update'
    ),

    path(
        'table-categories/<int:pk>/delete/',
        views.TableCategoryDeleteView.as_view(),
        name='tablecategory_delete'
    ),


    # TABLE

    path(
        'tables/',
        views.TableListView.as_view(),
        name='table_list'
    ),

    path(
        'tables/<int:pk>/',
        views.TableDetailView.as_view(),
        name='table_detail'
    ),

    path(
        'tables/add/',
        views.TableCreateView.as_view(),
        name='table_create'
    ),

    path(
        'tables/<int:pk>/edit/',
        views.TableUpdateView.as_view(),
        name='table_update'
    ),

    path(
        'tables/<int:pk>/delete/',
        views.TableDeleteView.as_view(),
        name='table_delete'
    ),


    # RESERVATION STATUS

    path(
        'reservation-status/',
        views.ReservationStatusListView.as_view(),
        name='reservationstatus_list'
    ),

    path(
        'reservation-status/add/',
        views.ReservationStatusCreateView.as_view(),
        name='reservationstatus_create'
    ),

    path(
        'reservation-status/<int:pk>/edit/',
        views.ReservationStatusUpdateView.as_view(),
        name='reservationstatus_update'
    ),

    path(
        'reservation-status/<int:pk>/delete/',
        views.ReservationStatusDeleteView.as_view(),
        name='reservationstatus_delete'
    ),


    # RESERVATION

    path(
        'reservations/',
        views.ReservationListView.as_view(),
        name='reservation_list'
    ),

    path(
        'reservations/<int:pk>/',
        views.ReservationDetailView.as_view(),
        name='reservation_detail'
    ),

    path(
        'reservations/add/',
        views.ReservationCreateView.as_view(),
        name='reservation_create'
    ),

    path(
        'reservations/<int:pk>/edit/',
        views.ReservationUpdateView.as_view(),
        name='reservation_update'
    ),

    path(
        'reservations/<int:pk>/cancel/',
        views.ReservationDeleteView.as_view(),
        name='reservation_cancel'
    ),

    # PAYMENT

    path(
        'payments/',
        views.PaymentListView.as_view(),
        name='payment_list'
    ),

    path(
        'payments/<int:pk>/',
        views.PaymentDetailView.as_view(),
        name='payment_detail'
    ),

    path(
        'payments/add/',
        views.PaymentCreateView.as_view(),
        name='payment_create'
    ),

    path(
        'payments/<int:pk>/edit/',
        views.PaymentUpdateView.as_view(),
        name='payment_update'
    ),

    # AUDIT LOG

    path(
        'audit-logs/',
        views.AuditLogListView.as_view(),
        name='auditlog_list'
    ),

    path(
        'audit-logs/<int:pk>/',
        views.AuditLogDetailView.as_view(),
        name='auditlog_detail'
    ),
]