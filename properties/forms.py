from django import forms
from .models import Property, Township, Plot, Inquiry


class CommaSeparatedListField(forms.CharField):
    widget = forms.Textarea

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('required', False)
        kwargs.setdefault('help_text', 'Enter comma-separated values.')
        kwargs.setdefault('widget', forms.Textarea(attrs={'rows': 3, 'style': 'font-family: monospace;'}))
        super().__init__(*args, **kwargs)

    def to_python(self, value):
        if value in self.empty_values:
            return []
        if isinstance(value, (list, tuple)):
            return [str(item).strip() for item in value if str(item).strip()]
        value = str(value)
        return [item.strip() for item in value.split(',') if item.strip()]

    def prepare_value(self, value):
        if isinstance(value, (list, tuple)):
            return ', '.join(str(item) for item in value)
        return value


class PropertyAdminForm(forms.ModelForm):
    amenities = CommaSeparatedListField()
    nearby_facilities = CommaSeparatedListField()

    class Meta:
        model = Property
        exclude = ['images', 'floor_plan_images']


class TownshipAdminForm(forms.ModelForm):
    amenities = CommaSeparatedListField()
    nearby_facilities = CommaSeparatedListField()
    unique_features = CommaSeparatedListField()
    approval_numbers = CommaSeparatedListField()

    class Meta:
        model = Township
        exclude = ['images']


class PlotAdminForm(forms.ModelForm):
    special_features = CommaSeparatedListField()
    receipt_numbers = CommaSeparatedListField()
    documents = CommaSeparatedListField()

    class Meta:
        model = Plot
        fields = '__all__'


class InquiryAdminForm(forms.ModelForm):
    notes = CommaSeparatedListField()
    tags = CommaSeparatedListField()

    class Meta:
        model = Inquiry
        fields = '__all__'
