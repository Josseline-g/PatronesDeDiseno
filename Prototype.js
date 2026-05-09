class Persona {
    constructor(nombre) {
        this.nombre = nombre;
    }

    clonar() {
        return new Persona(this.nombre);
    }
}

let persona1 = new Persona("Juan");
let persona2 = persona1.clonar();