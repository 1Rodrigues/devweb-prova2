from django.core.exceptions import ValidationError

def validar_minimo_palavras(value):
    total = len(value.split())
    if len(value.split()) < 20:
        raise ValidationError(f"o resumo deve ter pelo menos 20 palavras, foram informadas {total}")



def validar_tamanho_arquivo(file):
    limit = 10

    if file.size > limit * 1024 * 1024:
        raise ValidationError(f'Tamanho maximo é de {limit}mb')

