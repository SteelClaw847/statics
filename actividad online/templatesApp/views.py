from django.shortcuts import render


def infoUsuario(request):
    datos = {'ID':'19866976-8',
             'NOMBRE':'Maicol Navea',
             'EMAIL':'maicol.navea@inacapmail.com',
             'edad':27
            }
    return render(request,'templatesApp/userTemplate.html',datos)