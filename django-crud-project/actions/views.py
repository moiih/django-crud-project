from django.shortcuts import render, redirect # 'redirect' : It takes the 'url path' as argument and then redirects to that path.
from django.contrib import messages           # 'whereas 'render' : redirects to the given 'HTML page' instead of the path. 
from actions.forms import ActionsForm
from actions.models import ActionsModel

# Create your views here.

def ActionsView(request):
    if request.method =='POST':
        form = ActionsForm(request.POST)
        if form.is_valid():
            try:
                # name = form.cleaned_data['name']  ## When 'ModelForm' is used then 'cleaned_data['']' is not necessarily required.
                # email = form.cleaned_data['email']
                # password = form.cleaned_form['password']
                form.save()
                # messages.success(request, 'Details Recorded Successfully...!!')
                messages.success(request, '"Click Here To Update"')
            except:
                pass
    else:
        form = ActionsForm()
    
    #context = {'form':form}
    return render(request, 'new_user.html', {'form':form})  # This 'form' key will be used as the 'variable' in the 'Jinja Template Language'.


def update(request):    
    users = ActionsModel.objects.all()
    return render(request, 'updatepage.html', {'users':users})


def delete(request, id):
    users = ActionsModel.objects.get(id=id)
    users.delete()
    # users = ActionsModel.objects.all()
    # return render(request, '/update/', {'users':users})
    return redirect('/home/update/')


def edit(request, id):
    if request.method =='POST':
        target_user_object = ActionsModel.objects.get(pk=id)
        fm = ActionsForm(request.POST, instance = target_user_object)
        if fm.is_valid():
            fm.save()
            messages.success(request, 'Go Back To Update')
    else:
        target_user_object = ActionsModel.objects.get(pk=id)
        fm = ActionsForm(instance = target_user_object)
    
    context = {'form':fm}
    return render(request, 'edit_page.html', context)
            
        

        
