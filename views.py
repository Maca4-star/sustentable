from django.http import Http404, HttpResponse, HttpResponseRedirect
from django.shortcuts import redirect, render
from django.template import loader
from django.urls import reverse
from .models import Material

# Listado de materiales
def indexM(request):
    materiales = Material.objects.all()
    return render(request, 'indexM.html', {'mymembers': materiales})

# Guardar nuevo material
def addrecordM(request):
    if request.method == "POST":
        descripcion = request.POST.get('descripcion')
        proceso = request.POST.get('proceso')

        material = Material(descripcion=descripcion, proceso=proceso)
        material.save()
        return redirect('reciclados:indexM')  # usa el nombre de URL, no ruta hardcodeada

# Borrar material
def delete(request, idMaterial):
    try:
        material = Material.objects.get(idMaterial=idMaterial)
        material.delete()
    except Material.DoesNotExist:
        raise Http404("Material no encontrado")
    return redirect('reciclados:indexM')


# Guardar actualización
def updaterecordM(request, idMaterial):
    if request.method == "POST":
        descripcion = request.POST.get('descripcion')
        proceso = request.POST.get('proceso')
        material = Material.objects.get(idMaterial=idMaterial)
        material.descripcion = descripcion
        material.proceso = proceso
        material.save()
        return redirect('reciclados:indexM')

def addM(request):
    return render(request, "reciclados/addM.html")
