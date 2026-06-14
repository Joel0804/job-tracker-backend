from django.shortcuts import render
from .serializer import ApplicationSerializer, UserSerializer
from .models import Application
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .permission import IsOwner
from rest_framework.authtoken.models import Token 
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
# Create your views here.

class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    def get_queryset(self): #instance if we want to work with live request data than we need to work with self
        queryset = Application.objects.filter(user=self.request.user).order_by('-date') #user=self.request.user ensure that data belongs to the specifci user  
        status = self.request.query_params.get('status') # self.request is incoming http request,
        #query_param DRF dictionary-like object containing all URL query parameters
        #.get('status') tries to retrieve the value of the status parameter. Returns None if it's not present in the URL\ 
        company_name = self.request.query_params.get('company_name') # grab what user typed
        if status is not None: #Checks whether the caller actually passed a status query param
            queryset = queryset.filter(status__iexact=status) #filter with name
        if company_name is not None:
            queryset =  queryset.filter(company_name__icontains=company_name)
        return queryset #return actual filtered database
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)     
        
    

@api_view(['POST'])
def login(request):
    username = request.data.get('username') # take user input 
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password) #authenticate
    
    # if details are correct create token for the user 
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key,})
    
    #else invalid 
    return Response(
        {'error': 'invalid credential'},
        status=status.HTTP_401_UNAUTHORIZED
    )
    
@api_view(['POST'])
def register(request):
    serializer = UserSerializer(data=request.data) # request.data take data send to serialzer
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

#logout    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({"message": "Logged out successfully"})
    