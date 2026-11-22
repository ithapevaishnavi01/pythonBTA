
//interface

public class day16_2 {
    public static void main(String[] args) {
        BMW b = new BMW();
        b.start();
        b.speed();
        b.stop();

        Audi a = new Audi();
        a.start();
        a.speed();
        a.stop();
    }
}

interface car{
     void start();
     
     void stop();

      void speed();
}

class BMW implements car{
    public void start(){
        System.out.println("BMW is starting");
    }

    public void stop(){
        System.out.println("BMW is stopping");
    }

    public void speed(){
        System.out.println("BMW is running at 200km/hr");
    }
}

class Audi implements car{
    public void start(){
        System.out.println("Audi is starting");
    }

    public void stop(){
        System.out.println("Audi is stopping");
    }

    public void speed(){
        System.out.println("Audi is running at 250km/hr");
    }
}

