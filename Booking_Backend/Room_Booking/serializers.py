from rest_framework import serializers
from .models import Room, RoomImages,OccupiedDate,User
from django.contrib.auth.hashers import make_password

class RoomImagesSerializer(serializers.ModelSerializer):
        room = serializers.HyperlinkedRelatedField(
             view_name='room-detail',
             queryset = Room.objects.all())
        class Meta:
             model = RoomImages
             fields = ['id','image','caption','room']

class OccupiedDateSerializer(serializers.HyperlinkedModelSerializer):
       room = serializers.HyperlinkedRelatedField(
            view_name='room-detail',
            queryset = Room.objects.all()
       )
       user = serializers.HyperlinkedRelatedField(
            view_name='user-detail',
            queryset = User.objects.all()
       )
       class Meta:
            model = OccupiedDate
            fields = ['url','id','room','date','user']

class RoomSerializer(serializers.HyperlinkedModelSerializer):
    images = RoomImagesSerializer(many=True, read_only=True)
    occupiedDates = OccupiedDateSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['url','id','name','type','pricePerNight','currency','maxOccupancy','description','images','occupiedDates']

class UserSerializer(serializers.HyperlinkedModelSerializer):

    class Meta:
        model = User
        fields = ['url','id','username','password','email','full_name']
        extra_kwargs = {
            # 'password': {'write_only': True}
        }

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.password = make_password(password)
        user.save()
        return user
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)  # hash password on update
        instance.save()
        return instance