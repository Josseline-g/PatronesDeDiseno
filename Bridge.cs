interface IColor {
    void AplicarColor();
}

class Rojo : IColor {
    public void AplicarColor() {
        Console.WriteLine("Color rojo");
    }
}

class Figura {
    protected IColor color;

    public Figura(IColor color) {
        this.color = color;
    }
}