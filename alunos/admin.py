from django.contrib import admin

from .models import Curso
# Register your models here.
# 

# definindo  oque será mostrado
#na tabela para visualizacao do user
@admin.register(Curso)
 #classe que o django se baseará para mostrar o dados  
class CursoAdmin(admin.ModelAdmin):
    list_display=(
        "titulo",
        "carga_horaria",
        "vagas",
        "data_inicio",
        "nivel",
        "status",
        "descricao"
    )

