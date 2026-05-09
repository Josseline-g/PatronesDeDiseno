interface Componente {
    void mostrar();
}

class Archivo implements Componente {
    public void mostrar() {
        System.out.println("Mostrando archivo");
    }
}

class Carpeta implements Componente {
    private List<Componente> elementos = new ArrayList<>();

    public void agregar(Componente c) {
        elementos.add(c);
    }

    public void mostrar() {
        for(Componente c : elementos) {
            c.mostrar();
        }
    }
}