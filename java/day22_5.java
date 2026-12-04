public class day22_5 {
    //clone method in object class
    public static void main(String[] args) throws CloneNotSupportedException {
        student s1 = new student();
        s1.name = "sachin";
        s1.rollno = 10; 
        System.out.println(s1.name + " " + s1.rollno);
    }

    public static class student implements Cloneable{
        String name;
        int rollno;

        @Override
        protected Object clone() throws CloneNotSupportedException {
            return super.clone();
        }
    }
}
