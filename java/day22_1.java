public class day22_1 {



    //tostring method in object class
    public static void main(String[] args) {

        Student student = new Student();

        student.name = "sachin";
        student.rollno = 10;

        System.out.println(student);
    }

    static class Student {
        String name;
        int rollno;

        @Override
        public String toString() {
            return "name=" + name + ", rollno=" + rollno + "";
        }
    }
}