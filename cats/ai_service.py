import os
import google.generativeai as genai
from .models import Cat

def find_best_cat(user_preference):
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        return None, "API Key not configured."

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')

    cats = Cat.objects.all()
    if not cats:
        return None, "No cats available for adoption."

    cats_data = "\n".join([
        f"ID: {cat.id}, Nome: {cat.name}, Raça: {cat.breed}, Cor: {cat.color}, Idade: {cat.age}, Pelagem: {cat.coat}, Temperamento/Descrição: (Inferido da raça/idade)"
        for cat in cats
    ])

    prompt = f"""
    Estou procurando adotar um gato. Aqui está o que eu procuro: "{user_preference}"

    Aqui está a lista de gatos disponíveis:
    {cats_data}

    Com base na minha preferência, qual ID de gato é a melhor combinação?
    Retorne APENAS o ID do gato que melhor combina. Se nenhum gato combinar bem, retorne o ID da combinação mais próxima.
    Não adicione nenhuma explicação, apenas o número.
    """

    try:
        response = model.generate_content(prompt)
        best_cat_id = response.text.strip()
        
        # Clean up response if it contains extra text
        import re
        match = re.search(r'\d+', best_cat_id)
        if match:
            best_cat_id = int(match.group())
            return Cat.objects.get(id=best_cat_id), None
        else:
            return None, "Não foi possível determinar uma combinação pela resposta da IA."
            
    except Exception as e:
        return None, f"Erro da IA: {str(e)}"
