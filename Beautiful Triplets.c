/*https://www.hackerrank.com/challenges/beautiful-triplets/problem*/
int beautifulTriplets(int d, int arr_count, int* arr) {
    int count =0;
    for(int i=0;i<arr_count-2;i++)

        for(int j=i+1;j<arr_count-1;j++)
        {
            if((arr[j]-arr[i]) != d){
            continue;
            }
            for(int k=j+1;k<arr_count;k++)
            {

            

                if((arr[k]-arr[j])==d) 
                           count++;
            }
        }
            

return count;

}	It was a wonderful experience to crack IIIT Delhi aptitude, codechef and interview rounds. Thanks to Gate overflow, Kiran sir, geeksforgeeks