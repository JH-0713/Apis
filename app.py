from datetime import datetime
from shlex import join

from flask import Flask, jsonify, request, json
from sqlalchemy import select, try_cast
from sqlalchemy.util import methods_equivalent
from models import SessionLocalExemplo, Tabela_1, Tabela_1a, Tabela_a
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required, JWTManager
from functools import wraps

app = Flask(__name__)

db = SessionLocalExemplo()


@app.route('/get_lista_1', methods=['GET'])
def get_lista1():
    try:
        sql_list = select(Tabela_1)
        result_1 = db.execute(sql_list).scalars()
        list_1 = []
        for i in result_1:
            list_1.append(i.serialize())
        return jsonify(list_1)
    except Exception as e:
        print(f'error: {e}')
        return jsonify({'msg': str(e)})
    finally:
        db.close()


@app.route('/get_lista_a', methods=['GET'])
def get_lista_a():
    try:
        sql_list = select(Tabela_a)
        result_1 = db.execute(sql_list).scalars()
        list_1 = []
        for i in result_1:
            list_1.append(i.serialize())
        return jsonify(list_1)
    except Exception as e:
        print(f'error: {e}')
        return jsonify({'msg': str(e)})
    finally:
        db.close()


@app.route('/get_lista_1a', methods=['GET'])
def get_lista_1a():
    try:
        sql_tabela = select(Tabela_1a.id_1a,Tabela_1.texto,Tabela_a.texto1).join(Tabela_1,
            Tabela_1a.id1 == Tabela_1.id_1).join(Tabela_a, Tabela_1a.ida == Tabela_a.id_a)
        result_table = db.execute(sql_tabela).all()

        lista_resultados = []

        for id_t1a, nome_1, nome_a in result_table:
            lista_resultados.append({
                "id_tabela_1a": id_t1a,
                "nome_1": nome_1,
                "nome_a": nome_a
            })
        return jsonify(lista_resultados)
    except Exception as e:
        print(f'error: {e}')
        return jsonify({'msg': str(e)})
    finally:
        db.close()


@app.route('/post_lista_1', methods=['POST'])
def post_lista_1():
    dados = request.get_json()
    texto = dados.get('form-text')
    numero = int(dados.get('form-num'))
    escolha = dados.get('form-esc')
    if not texto or not numero or not escolha:
        return jsonify({'msg': "Erro Valor não encontrado"})
    try:
        l1 = Tabela_1(texto=texto, numero=numero, escolha=escolha)
        db.add(l1)
        db.commit()
        return jsonify({"msg": "Cadastro Concluido", "status": "Success"})
    except Exception as e:
        db.rollback()
        print(f'Error: {e}')
        return jsonify({"msg": f"Erro oa registrar usuario: {str(e)}", "status": "ERROR"})
    finally:
        db.close()


@app.route('/post_lista_a', methods=['POST'])
def post_lista_a():
    dados = request.get_json()
    texto1 = dados.get('form-text1')
    numero1 = dados.get('form-num1')
    if not texto1 or not numero1:
        return jsonify({'msg': "Erro Valor não encontrado"})
    try:
        l1 = Tabela_a(texto1=texto1, numero1=int(numero1))
        db.add(l1)
        db.commit()
        return jsonify({"msg": "Cadastro Concluido", "status": "Success"})
    except Exception as e:
        db.rollback()
        print(f'Error: {e}')
        return jsonify({"msg": f"Erro oa registrar usuario: {str(e)}", "status": "ERROR"})
    finally:
        db.close()


@app.route("/post_lista_1a", methods=['POST'])
def post_lista_1a():
    dados = request.get_json()
    id_1 = dados.get('form-id-1')
    id_a = dados.get('form-id-a')
    if not id_1 or not id_a:
        return jsonify({'msg': "Erro Valor não encontrado"})
    try:
        la1 = Tabela_1a(id1=int(id_1), ida=int(id_a))
        db.add(la1)
        db.commit()
        return jsonify({"msg": "Cadastro Concluido", "status": "Success"})
    except Exception as e:
        db.rollback()
        print(f'Error: {e}')
        return jsonify({"msg": f"Erro oa registrar usuario: {str(e)}", "status": "ERROR"})
    finally:
        db.close()


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5004)
