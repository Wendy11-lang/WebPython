from flask import Flask, render_template, request, redirect, url_for, flash, get_flashed_messages


import conexion as db
from conexion import create_connection

app = Flask(__name__)
app.secret_key = 'mi_clave_secreta_segura_123'
@app.route ('/home')
def home():
    return "Hola - Wendy Gualteros"

@app.route ('/index')
def index ():
    return render_template  ('index.html')

@app.route ('/')
def base ():
    return render_template  ('base.html')

@app.route('/mision', methods=['GET', 'POST'])
def mision():
    if request.method == 'POST':
        codsede = request.form['codsede']
        desede = request.form['desede']
        dirsede = request.form['dirsede']
        idciudad = request.form['idciudad']

        print(f"Código: {codsede}, Descripción: {desede}, Dirección: {dirsede}, Ciudad: {idciudad}")

        conn = db.create_connection()
        cursor = conn.cursor()

        try:
            sql = "INSERT INTO sede (codsede, descripcion, direccion, idciudad) VALUES (%s, %s, %s, %s)"
            data = (codsede, desede, dirsede, idciudad)
            cursor.execute(sql, data)
            conn.commit()
            print("✅ Sede registrada correctamente")
        except Exception as e:
            print(f"❌ Error al registrar sede: {e}")
        finally:
            cursor.close()
            conn.close()

        return render_template('mision.html')
    else:
        return render_template('mision.html')

@app.route ('/vision')
def vision ():
    return render_template  ('vision.html')

@app.route ('/sedes')
def sedes ():
    return render_template  ('sedes.html')

@app.route('/sedeok', methods=['GET', 'POST'])
def sedeok():
    if request.method == 'POST':
        codsede = request.form['codsede']
        desede = request.form['desede']
        dirsede = request.form['dirsede']
        idciudad = request.form['idciudad']

        conn = db.create_connection()
        cursor = conn.cursor()

        sql = "INSERT INTO sede (codsede, descripcion, direccion, idciudad) VALUES (%s, %s, %s, %s)"
        data = (codsede, desede, dirsede, idciudad)

        try:
            cursor.execute(sql, data)
            conn.commit()
            print("✅ Sede registrada correctamente")
        except Exception as e:
            print(f"❌ Error al insertar la sede: {e}")
        finally:
            cursor.close()
            conn.close()

        return render_template('sedeok.html', codsede=codsede, desede=desede, dirsede=dirsede, idciudad=idciudad)
    else:
        return render_template('sedes.html')

@app.route('/ciudad', methods=['GET', 'POST'])
def ciudad():
    if request.method == 'POST':
        idciudad = request.form['idciudad']
        descrip = request.form['descrip']

        print(f"Código de ciudad: {idciudad}, Descripción: {descrip}")

        conn = db.create_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO ciudad (idciudad, descripcion) VALUES (%s, %s)"
        data = (idciudad, descrip)

        try:
            cursor.execute(sql, data)
            conn.commit()
            print("✅ Ciudad registrada correctamente")
        except Exception as e:
            print(f"❌ Error al insertar la ciudad: {e}")
        finally:
            cursor.close()
            conn.close()

        return redirect(url_for('listaciudad'))
    else:
        return render_template('ciudad.html')


@app.route('/listaciudad', methods=['GET'])
def listaciudad():
    conn = db.create_connection()
    cursor = conn.cursor()
    sql = "SELECT idciudad, descripcion FROM ciudad"

    try:
        cursor.execute(sql)
        ciudad = cursor.fetchall()
        print("✅ Ciudades obtenidas correctamente")
    except Exception as e:
        print(f"❌ Error al obtener ciudades: {e}")
        ciudad = []
    finally:
        cursor.close()
        conn.close()

    return render_template('listaciudad.html', ciudad=ciudad)

        
@app.route('/eliminar/<int:codsede>', methods=['GET'])
def eliminar(codsede):
    print(f"Intentando eliminar codsede: {codsede}")
    conn = create_connection()
    print("Conexión creada")
    cursor = conn.cursor()
    sql = "DELETE FROM sede WHERE codsede = %s"
    cursor.execute(sql, (codsede,))

    try:
        cursor.execute(sql, (codsede,))
        conn.commit()
        print("Registro eliminado correctamente")
    except Exception as e:
        print(f"Error al eliminar el registro: {e}")
    finally:
        cursor.close()
        conn.close()

    return redirect('/listasedes')

@app.route('/editarsede/<int:codsede>', methods=['GET', 'POST'])
def editarsede(codsede):
    conn = db.create_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        descripcion = request.form['descripcion']
        direccion = request.form['direccion']
        idciudad = request.form['idciudad']

        sql = "UPDATE sede SET descripcion = %s, direccion = %s, idciudad = %s WHERE codsede = %s"
        valores = (descripcion, direccion, idciudad, codsede)
        cursor.execute(sql, valores)
        conn.commit()

        return redirect(url_for('listasedes'))

    else:
        cursor.execute("SELECT codsede, descripcion, direccion, idciudad FROM sede WHERE codsede = %s", (codsede,))
        sede = cursor.fetchone()
        return render_template('editarsede.html', sede=sede)



@app.route('/editarciudad/<int:id_ciudad>', methods=['GET', 'POST'])
def editar_ciudad(id_ciudad):
    conn = create_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        nueva_id = request.form['idciudad']
        nueva_descripcion = request.form['descrip']

        try:
            sql = "UPDATE ciudad SET idciudad = %s, descripcion = %s WHERE idciudad = %s"
            data = (nueva_id, nueva_descripcion, id_ciudad)
            cursor.execute(sql, data)
            conn.commit()
            print(f"✅ Ciudad actualizada (filas afectadas: {cursor.rowcount})")
        except Exception as e:
            print(f"❌ Error al actualizar ciudad: {e}")
        finally:
            cursor.close()
            conn.close()

        return redirect(url_for('listaciudad'))

    else:
        sql = "SELECT idciudad, descripcion FROM ciudad WHERE idciudad = %s"
        cursor.execute(sql, (id_ciudad,))
        ciudad = cursor.fetchone()
        cursor.close()
        conn.close()

        if ciudad:
            return render_template('editarciudad.html', ciudad=ciudad)
        else:
            return "Ciudad no encontrada", 404


@app.route('/listasedes')
def listasedes():
    conn = db.create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT codsede, descripcion, direccion, idciudad FROM sede")
    sedes = cursor.fetchall()
    conn.close()
    return render_template('listasedes.html', sedes=sedes)
@app.route('/eliminar_ciudad/<int:id_ciudad>', methods=['GET'])
def eliminar_ciudad(id_ciudad):
    conn = db.create_connection()
    cursor = conn.cursor()
    try:
        sql = "DELETE FROM ciudad WHERE idciudad = %s"
        cursor.execute(sql, (id_ciudad,))
        conn.commit()
        flash("✅ Ciudad eliminada correctamente", "success")
    except Exception as e:
        print(f"Error al eliminar la ciudad: {e}")
        flash("❌ No se puede eliminar esta ciudad porque tiene sedes asociadas.", "danger")
    finally:
        cursor.close()
        conn.close()
    return redirect(url_for('listaciudad'))


app.run(host='0.0.0.0', port=81, debug=True)
