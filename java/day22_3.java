import java.util.Objects;

public class day22_3 {
    
    //hashcode method in object class
    public static void main(String[] args) {
        student s1 = new student();
        s1.name = "sachin";
        s1.rollno = 10; 

        student s2 = new student();
        s2.name = "sachin";
        s2.rollno = 10;

        System.out.println(s1.hashCode());  
        System.out.println(s2.hashCode());
        System.out.println(s1.hashCode()==s2.hashCode());
    }

    static class student{
        String name;
        int rollno;
        
        @Override 
        public int hashCode() {
        
            return Objects.hash(name, rollno);        }

    }
}

