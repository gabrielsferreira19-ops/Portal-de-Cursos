from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .form import CursoForm
 
# Create your views here.
from .models import Curso

def inicio(request):
    lista_cursos = Curso.objects.order_by("titulo")
    contexto = {'cursos': lista_cursos}

    return render(request,'alunos/inicio.html',contexto)

def cursos(request):
   lista_cursos = Curso.objects.order_by("titulo")
  
   contexto = {'cursos': lista_cursos}
   
   return render(request, 'alunos/cursos.html', contexto)


def sobre(request):
    return render(request, 'alunos/sobre.html')

def painel_cursos (request):
    lista_cursos = Curso.objects.order_by('titulo')
    contexto  = {
        'cursos' : lista_cursos,
        'total_curso' : lista_cursos.count
 
    }
    return render(request,
                  'alunos/painel/cursos_dashboard.html',
                  contexto)

def curso_criar(request):
    if request.method == 'POST' :
        form = CursoForm(request.POST)

        if form.is_valid() :
            form.save()
            return redirect('alunos:painel_cursos')
    else:
        form = CursoForm()
        
    contexto = {
        'form': form,
        'titulo_pagina': 'Novo curso' 
    }

    return render(request,'alunos/curso_form.html', contexto)


def curso_editar(request, pk):
    curso = get_object_or_404(Curso,pk=pk)


    if request.method == 'POST' :
        form = CursoForm(request.POST,instance=curso)

        if form.is_valid() :
            form.save()
            return redirect('alunos:painel_cursos')
    else:
        form = CursoForm(instance=curso)
        
    contexto = {
        'form': form,
        'titulo_pagina': 'Editar curso' 
    }

    return render(request,'alunos/curso_form.html', contexto)

def curso_deletar(request,pk):
    curso = get_object_or_404(Curso,pk=pk)

    if request.method == 'POST' :
        curso.delete()
        return redirect('alunos:painel_cursos')
    else:
        return render(request,'alunos/curso_confirmar_exclusao.html')
