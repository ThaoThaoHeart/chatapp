from django.shortcuts import render
from .models import ChatRoom, ChatMessage

def index(request):
    chatrooms = ChatRoom.objects.all()
    return render(request, 'myapp/index.html', {'chatrooms': chatrooms})

def chatroom(request, slug):
    chatroom = ChatRoom.objects.get(slug=slug)
    message = ChatMessage.objects.filter(room=chatroom)[0:25]
    return render(request, 'myapp/room.html', {'chatroom': chatroom, 'messages': message})
