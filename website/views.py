from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout 
from django.contrib import messages


def home(request):
	#Check to see if user logged in

	if request.method == 'POST':
		username = request.POST['IdNumber']
		password = request.POST['password']

		#Authenticate User
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			messages.success(request, "Login Successfull")
			return redirect('home')
		else:
			messages.success(request, "There was an error during login, Please Try Again.")
		return redirect('home')
	else:
		return render(request,'home.html',{})

def logout_user(request):
	logout(request)
	messages.success(request, "You Have Successfully Loggoed Out...!")
	return  redirect('home')

def register_user(request):
	return render(request, 'register.html', {})