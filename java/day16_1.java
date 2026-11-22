
//abstract class

public class day16_1 {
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

abstract class car{
     void start(){
        System.out.println("car is starting");
     }
     
     void stop(){
        System.out.println("car is stopping");
     }

     abstract void speed();
}

class BMW extends car{
    void speed(){
        System.out.println("BMW is running at 200km/hr");
    }
}

class Audi extends car{
    void speed(){
        System.out.println("Audi is running at 250km/hr");
    }
}

