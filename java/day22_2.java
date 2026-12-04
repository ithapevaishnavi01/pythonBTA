public class day22_2 {
    //equals method in object class
    public static void main(String[] args) {
        student s1 = new student();
        s1.name = "sachin";
        s1.rollno = 10; 

        student s2 = new student();
        s2.name = "sachin";
        s2.rollno = 10;

        System.out.println(s1.equals(s2));  


    }

    static class student{
        String name;
        int rollno;
        
        @Override 
        public boolean equals(Object obj) {
            student s = (student)obj;
            return this.name.equals(s.name) && this.rollno==s.rollno;
        }

    }
}
