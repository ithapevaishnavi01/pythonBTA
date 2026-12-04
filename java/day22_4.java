public class day22_4 {
    //getclass method in object class
    public static void main(String[] args) {
        student s1 = new student();
        s1.name = "sachin";
        s1.rollno = 10; 

        student s2 = new student();
        s2.name = "sachin";
        s2.rollno = 10;

        System.out.println(s1.getClass());
        System.out.println(s2.getClass());
        System.out.println(s1 instanceof student ); //true

         //instaceof operator --> check if an object is an instance of a class or not

    }

    static class student{
        String name;
        int rollno;



    }

}
