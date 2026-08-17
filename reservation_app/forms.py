from django import forms

from .models import (
    Customer,
    TableCategory,
    Table,
    ReservationStatus,
    Reservation,
    Payment,
)


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
        ]


class TableCategoryForm(forms.ModelForm):
    class Meta:
        model = TableCategory
        fields = [
            'name',
            'description',
        ]


class TableForm(forms.ModelForm):
    class Meta:
        model = Table
        fields = [
            'table_number',
            'category',
            'capacity',
        ]


class ReservationStatusForm(forms.ModelForm):
    class Meta:
        model = ReservationStatus
        fields = [
            'name',
        ]


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation

        fields = [
            'customer',
            'table',
            'status',
            'reservation_date',
            'start_time',
            'end_time',
            'number_of_guests',
        ]

        widgets = {
            'reservation_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'start_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),

            'end_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),

            'number_of_guests': forms.NumberInput(
                attrs={'min': 1}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        number_of_guests = cleaned_data.get('number_of_guests')
        table = cleaned_data.get('table')

        if number_of_guests is not None:
            if number_of_guests <= 0:
                self.add_error(
                    'number_of_guests',
                    'Number of guests must be positive.'
                )

        if start_time and end_time:
            if end_time <= start_time:
                self.add_error(
                    'end_time',
                    'End time must be later than start time.'
                )

        if table and number_of_guests:
            if number_of_guests > table.capacity:
                self.add_error(
                    'number_of_guests',
                    'Number of guests exceeds the table capacity.'
                )

        return cleaned_data


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'reservation',
            'amount',
            'payment_status',
        ]