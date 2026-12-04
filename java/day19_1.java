public class day19_1 {
    public static void main(String[] args) {
        Outer outer = new Outer();
        Outer.iner iner = new Outer.iner();
        iner.fun(outer);
    }
}

//  static netsted class
class Outer{

    static int x = 4 ;
    int y=10;

    static class iner{

        // Outer outer;

        // inner(Outer outer){
        //     this.outer = outer;
        // } 
        
        void fun(Outer outer){
            System.out.println("hello");
            System.out.println(x);
            // System.out.println(y); //error 
            System.out.println(outer.y);
            
        }
    }
}
