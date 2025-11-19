from rest_framework import serializers
from .models import Doctor, Department, DoctorAvailability, MedicalNote


class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAvailability
        fields = '__all__'
        


class DoctorSerializer(serializers.ModelSerializer):
    
    experience_years = serializers.SerializerMethodField()
    
    class Meta:
        model = Doctor
        fields = [
            'first_name',
            'last_name',
            'qualification',
            'contact_number',
            'email',
            'address',
            'biography',
            'is_on_vacation',
            'experience_years',
        ]
        
    def get_experience_years(self, obj):
        from datetime import date
        first_availability = obj.availabilities.order_by('start_date').first()
        if first_availability is None:
            return 0
        today = date.today()
        experience_timedelta = today - first_availability.start_date
        experience = experience_timedelta.days // 365
        return experience
        
    def validate_email(self, value):
        if "@example.com" not in value:
            raise serializers.ValidationError("Invalid email address, must be from example.com domain.")
        return value
    
    def validate(self, attrs):
        if len(attrs['contact_number']) < 10 and attrs['is_on_vacation']:
            print(attrs)
            raise serializers.ValidationError(
                "Contact number must be at least 10 digits if the doctor is on vacation."
            )
        return super().validate(attrs)
        

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'



class MedicalNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalNote
        fields = '__all__'