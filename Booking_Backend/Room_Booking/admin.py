from django.contrib import admin
from .models import Room,RoomImages,OccupiedDate,User
# Register your models here.
admin.site.register(Room)
admin.site.register(RoomImages)
admin.site.register(OccupiedDate)
admin.site.register(User)
