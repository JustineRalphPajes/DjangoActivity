from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import CustomerForm
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import (
    Customer,
    TableCategory,
    Table,
    ReservationStatus,
    Reservation,
    Payment,
    AuditLog,
)

from .forms import (
    CustomerForm,
    TableCategoryForm,
    TableForm,
    ReservationStatusForm,
    ReservationForm,
    PaymentForm,
)


# CUSTOMER

class CustomerListView(ListView):
    model = Customer
    template_name = 'reservation_app/customers/customer_list.html'
    context_object_name = 'customers'


class CustomerDetailView(DetailView):
    model = Customer
    template_name = 'reservation_app/customers/customer_details.html'
    context_object_name = 'customer'


class CustomerCreateView(CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'reservation_app/customers/customer_form.html'
    success_url = reverse_lazy('reservation_app:customer_list')


class CustomerUpdateView(UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'reservation_app/customers/customer_form.html'
    success_url = reverse_lazy('reservation_app:customer_list') 


class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = 'reservation_app/customers/customer_confirm_delete.html'
    success_url = reverse_lazy('reservation_app:customer_list')


# TABLE CATEGORY

class TableCategoryListView(ListView):
    model = TableCategory


class TableCategoryDetailView(DetailView):
    model = TableCategory


class TableCategoryCreateView(CreateView):
    model = TableCategory
    form_class = TableCategoryForm


class TableCategoryUpdateView(UpdateView):
    model = TableCategory
    form_class = TableCategoryForm


class TableCategoryDeleteView(DeleteView):
    model = TableCategory
    success_url = reverse_lazy(
        'reservation_app:tablecategory_list'
    )


# TABLE

class TableListView(ListView):
    model = Table


class TableDetailView(DetailView):
    model = Table


class TableCreateView(CreateView):
    model = Table
    form_class = TableForm


class TableUpdateView(UpdateView):
    model = Table
    form_class = TableForm


class TableDeleteView(DeleteView):
    model = Table
    success_url = reverse_lazy(
        'reservation_app:table_list'
    )


# RESERVATION STATUS

class ReservationStatusListView(ListView):
    model = ReservationStatus


class ReservationStatusCreateView(CreateView):
    model = ReservationStatus
    form_class = ReservationStatusForm


class ReservationStatusUpdateView(UpdateView):
    model = ReservationStatus
    form_class = ReservationStatusForm


class ReservationStatusDeleteView(DeleteView):
    model = ReservationStatus
    success_url = reverse_lazy(
        'reservation_app:reservationstatus_list'
    )


# RESERVATION

class ReservationListView(ListView):
    model = Reservation

    def get_queryset(self):
        queryset = Reservation.objects.select_related(
            'customer',
            'table',
            'status'
        )

        customer_id = self.request.GET.get('customer')
        reservation_date = self.request.GET.get(
            'reservation_date'
        )

        if customer_id:
            queryset = queryset.filter(
                customer_id=customer_id
            )

        if reservation_date:
            queryset = queryset.filter(
                reservation_date=reservation_date
            )

        return queryset


class ReservationDetailView(DetailView):
    model = Reservation


class ReservationCreateView(CreateView):
    model = Reservation
    form_class = ReservationForm

    def form_valid(self, form):
        response = super().form_valid(form)

        AuditLog.objects.create(
            reservation=self.object,
            action='Created',
            description='Reservation was created.'
        )

        return response


class ReservationUpdateView(UpdateView):
    model = Reservation
    form_class = ReservationForm

    def form_valid(self, form):
        response = super().form_valid(form)

        AuditLog.objects.create(
            reservation=self.object,
            action='Updated',
            description='Reservation was updated.'
        )

        return response


class ReservationDeleteView(DeleteView):
    model = Reservation
    success_url = reverse_lazy(
        'reservation_app:reservation_list'
    )


# PAYMENT

class PaymentListView(ListView):
    model = Payment


class PaymentDetailView(DetailView):
    model = Payment


class PaymentCreateView(CreateView):
    model = Payment
    form_class = PaymentForm


class PaymentUpdateView(UpdateView):
    model = Payment
    form_class = PaymentForm
    success_url = reverse_lazy(
        'reservation_app:payment_list'
    )


# AUDIT LOG

class AuditLogListView(ListView):
    model = AuditLog

    def get_queryset(self):
        queryset = AuditLog.objects.select_related(
            'reservation'
        )

        reservation_id = self.request.GET.get(
            'reservation'
        )

        if reservation_id:
            queryset = queryset.filter(
                reservation_id=reservation_id
            )

        return queryset


class AuditLogDetailView(DetailView):
    model = AuditLog