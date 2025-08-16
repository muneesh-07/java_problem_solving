public class Main{
    public static void main(String[] args) {
        LL list = new LL();
        list.insertFirst(10);
        list.insertFirst(20);
        list.insertFirst(30);
        list.insertFirst(40);
        list.insertEnd(5);
        list.insert(45,3);
        System.out.println(list.deleteIndex(3));

        list.Display();
    }
}