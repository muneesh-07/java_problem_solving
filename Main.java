

public class Main {
    public static void main(String[] args) {
        int Arr[][] = {{1,2,3,4},
                        {14,15,16,5},
                        {13,20,17,6},
                        {11,10,9,8}};
        int rowStart = 0, rowEnd = Arr.length;
        int colStart = 0, colEnd = Arr[0].length;


        while(rowStart<rowEnd && colStart<colEnd){
            //print top row(left to right)
            for(int i =colStart;i<colEnd;i++){
                System.out.println(Arr[rowStart][i] + " ");
            }
            rowStart += 1;
            //Print right side column(Top to bottom)
            for(int j=rowStart;j<rowEnd;j++){
                System.out.println(Arr[j][colEnd-1] + " ");
            }
            //print bottom(right to left)
            colEnd -= 1;
            for(int k=colEnd-1;k>=colEnd;k--){
                System.out.println(Arr[rowEnd-1][k]);
            }
            rowEnd -= 1;
            //print Left(bottom to top)
            for(int k=rowEnd-1;k>rowStart;k--){
                System.out.println(Arr[k][colStart]);
            }
            colStart += 1;


        }


    }
}
 