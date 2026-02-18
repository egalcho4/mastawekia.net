from rest_framework import serializers
from .models import User, Category, Tender, Requirement, Document, SavedTender
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 
                 'company_name', 'industry', 'phone', 'address']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    
    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data.get('password'))
        return super().create(validated_data)

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class RequirementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Requirement
        fields = ['id', 'description']

class DocumentSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    
    class Meta:
        model = Document
        fields = ['id', 'name', 'size', 'url']
    
    def get_url(self, obj):
        request = self.context.get('request')
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None

class TenderSerializer(serializers.ModelSerializer):
    requirements = RequirementSerializer(many=True, read_only=True)
    documents = DocumentSerializer(many=True, read_only=True)
    days_left = serializers.IntegerField(read_only=True)
    is_saved = serializers.SerializerMethodField()
    
    class Meta:
        model = Tender
        fields = ['id', 'title', 'description', 'category', 'budget', 'published_date', 
                 'closing_date', 'status', 'organization', 'location', 'requirements', 
                 'documents', 'contact_person', 'contact_email', 'contact_phone', 
                 'days_left', 'is_saved']
    
    def get_is_saved(self, obj):
        user = self.context.get('request').user
        if user.is_authenticated:
            return SavedTender.objects.filter(user=user, tender=obj).exists()
        return False

class SavedTenderSerializer(serializers.ModelSerializer):
    tender = TenderSerializer(read_only=True)
    
    class Meta:
        model = SavedTender
        fields = ['id', 'tender', 'saved_at']