# -*- coding: utf-8 -*-
#
# Gerenciador de Férias Simples (Usando Flask e Replit DB)
#
# Este aplicativo utiliza o Replit Database para persistir os dados
# e o framework Flask para servir o frontend em um único arquivo.

from flask import Flask, request, redirect, url_for, render_template_string
from replit import db
import json
from datetime import datetime

app = Flask(__name__)

# --- Configuração do Replit DB ---
# A chave 'vacations' armazenará uma lista de objetos de férias.
DB_KEY = "vacations"

def get_vacations():
    """Recupera a lista de férias do Replit DB. Inicializa se não existir."""
    vacs_json = db.get(DB_KEY, "[]")
    try:
        vacs = json.loads(vacs_json)
        # Garante que as datas sejam tratadas como strings para HTML
        for v in vacs:
            v['start_date'] = str(v['start_date'])
            v['end_date'] = str(v['end_date'])
        return vacs
    except json.JSONDecodeError:
        return []

def save_vacations(vacations):
    """Salva a lista atualizada de férias no Replit DB."""
    # O Replit DB só armazena strings ou listas/dicts JSON válidos.
    db[DB_KEY] = json.dumps(vacations)


# --- Template HTML/CSS/JS (Usando Tailwind CDN) ---

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gerenciador de Férias</title>
    <!-- Carrega o Tailwind CSS para estilização moderna e responsiva -->
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #f7f9fb; }
        .card { background-color: white; border-radius: 1rem; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05); }
        .btn-primary { transition: background-color 0.2s; }
        .btn-primary:hover { background-color: #2563eb; }
    </style>
</head>
<body class="p-4 sm:p-8 min-h-screen">
    <div class="max-w-4xl mx-auto">
        <h1 class="text-3xl sm:text-4xl font-extrabold text-gray-800 mb-8 text-center">
            🚀 Gestão de Férias
        </h1>

        <!-- SEÇÃO DE ADICIONAR NOVO PEDIDO -->
        <div class="card p-6 mb-10">
            <h2 class="text-2xl font-semibold text-blue-600 mb-4">Adicionar Novo Pedido</h2>
            <form method="POST" action="/add" class="space-y-4">
                <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
                    <div class="md:col-span-2">
                        <label for="name" class="block text-sm font-medium text-gray-700">Nome do Colaborador</label>
                        <input type="text" id="name" name="name" required
                               class="mt-1 block w-full rounded-lg border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 p-2 border"
                               placeholder="Ex: João Silva">
                    </div>
                    <div>
                        <label for="start_date" class="block text-sm font-medium text-gray-700">Data de Início</label>
                        <input type="date" id="start_date" name="start_date" required
                               class="mt-1 block w-full rounded-lg border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 p-2 border">
                    </div>
                    <div>
                        <label for="end_date" class="block text-sm font-medium text-gray-700">Data de Fim</label>
                        <input type="date" id="end_date" name="end_date" required
                               class="mt-1 block w-full rounded-lg border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 p-2 border">
                    </div>
                </div>
                <div class="flex justify-end">
                    <button type="submit"
                            class="btn-primary px-6 py-2 bg-blue-600 text-white font-semibold rounded-full hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2">
                        Registrar Férias
                    </button>
                </div>
            </form>
        </div>

        <!-- SEÇÃO DE LISTA DE PEDIDOS -->
        <div class="card p-6">
            <h2 class="text-2xl font-semibold text-gray-800 mb-4">Pedidos Registrados ({{ len(vacations) }})</h2>
            
            {% if vacations %}
            <div class="overflow-x-auto">
                <table class="min-w-full divide-y divide-gray-200">
                    <thead class="bg-gray-50">
                        <tr>
                            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                Colaborador
                            </th>
                            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                Início
                            </th>
                            <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                Fim
                            </th>
                            <th scope="col" class="relative px-6 py-3">
                                Ações
                            </th>
                        </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                        {% for vac in vacations %}
                        <tr class="hover:bg-gray-50">
                            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                                {{ vac.name }}
                            </td>
                            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                {{ vac.start_date | format_date }}
                            </td>
                            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                {{ vac.end_date | format_date }}
                            </td>
                            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                                <form method="POST" action="/delete" onsubmit="return confirm('Tem certeza que deseja remover este pedido de férias?');" class="inline">
                                    <input type="hidden" name="id" value="{{ loop.index0 }}">
                                    <button type="submit" class="text-red-600 hover:text-red-900 font-medium p-1 rounded-full hover:bg-red-50">
                                        Excluir
                                    </button>
                                </form>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            {% else %}
            <p class="text-center text-gray-500 py-8 border border-dashed rounded-lg bg-gray-50">
                Nenhum pedido de férias registrado ainda. Adicione o primeiro acima!
            </p>
            {% endif %}
        </div>
        
        <p class="mt-8 text-center text-sm text-gray-400">
            *Dados armazenados de forma persistente no Replit Database (Free Tier).
        </p>
    </div>
</body>
</html>
"""

# --- Filtro para formatação de data (opcional, mas bom para UX) ---
def format_date(date_str):
    """Formata a data de YYYY-MM-DD para DD/MM/YYYY."""
    try:
        # Tenta analisar a data no formato ISO
        dt_object = datetime.strptime(date_str, '%Y-%m-%d')
        return dt_object.strftime('%d/%m/%Y')
    except (ValueError, TypeError):
        return date_str

app.jinja_env.filters['format_date'] = format_date

# --- Rotas do Flask ---

@app.route('/')
def index():
    """Rota principal que exibe a lista de férias e o formulário."""
    vacations = get_vacations()
    # Passa a lista de férias para o template HTML
    return render_template_string(HTML_TEMPLATE, vacations=vacations)

@app.route('/add', methods=['POST'])
def add_vacation():
    """Adiciona um novo pedido de férias."""
    name = request.form.get('name')
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date')

    if name and start_date and end_date:
        new_vac = {
            "name": name,
            "start_date": start_date,
            "end_date": end_date,
            # Poderia adicionar um campo 'status': 'Pendente', 'Aprovado', etc.
        }

        vacations = get_vacations()
        vacations.append(new_vac)
        save_vacations(vacations)
    
    return redirect(url_for('index'))

@app.route('/delete', methods=['POST'])
def delete_vacation():
    """Remove um pedido de férias com base no seu índice (id) na lista."""
    try:
        # O 'id' é o índice na lista Python
        vacation_id = int(request.form.get('id')) 
    except (ValueError, TypeError):
        # Redireciona se o ID for inválido
        return redirect(url_for('index'))

    vacations = get_vacations()
    
    # Remove se o ID for válido e estiver dentro dos limites da lista
    if 0 <= vacation_id < len(vacations):
        vacations.pop(vacation_id)
        save_vacations(vacations)

    return redirect(url_for('index'))

if __name__ == '__main__':
    # O Replit roda automaticamente o arquivo principal
    # Se você estiver em um ambiente local, rode com app.run(debug=True)
    app.run(host='0.0.0.0', port=8080)
