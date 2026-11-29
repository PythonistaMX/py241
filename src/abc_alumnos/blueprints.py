from apiflask import APIBlueprint, abort
from auth import login_required
from models import db, Alumno
from schemas import AlumnoSchema, AlumnoInSchema
from marshmallow.exceptions import ValidationError

abc_alumnos = APIBlueprint('abc_alumno', __name__)

@abc_alumnos.get("/")
@abc_alumnos.output(AlumnoSchema(many=True))
def vuelca_base():
    return Alumno.query.all()

@abc_alumnos.get("/<int:cuenta>")
@abc_alumnos.output(AlumnoSchema)
def despliega_alumno(cuenta):
    return Alumno.query.get_or_404(cuenta)

@abc_alumnos.delete("/<int:cuenta>")
@abc_alumnos.output(AlumnoSchema)
@login_required
def elimina_alumno(cuenta):
    alumno = Alumno.query.get_or_404(cuenta)
    db.session.delete(alumno)
    db.session.commit()
    return alumno
    
@abc_alumnos.post("/<int:cuenta>")
@abc_alumnos.output(AlumnoSchema)
@abc_alumnos.input(AlumnoInSchema, arg_name='data')
def crea_alumno(cuenta, data):
    if Alumno.query.filter_by(cuenta=cuenta).first():
        abort(409)
    else: 
        data["cuenta"] = cuenta
        try:
            alumno = Alumno(**AlumnoSchema().load(data))
        except ValidationError:
            return abort(400)
        db.session.add(alumno)
        db.session.commit()
        return alumno

@abc_alumnos.put("/<int:cuenta>")
@abc_alumnos.output(AlumnoSchema)
@abc_alumnos.input(AlumnoInSchema, arg_name='data')
@login_required
def sustituye_alumno(cuenta, data):
    alumno = Alumno.query.get_or_404(cuenta)
    db.session.delete(alumno)
    data["cuenta"] = cuenta
    nuevo_alumno = Alumno(**data)
    db.session.add(nuevo_alumno)
    db.session.commit()
    return nuevo_alumno
