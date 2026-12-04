/*@snip main*/
#include <stdio.h>
int main()
{
   int n, somma;

   scanf("%d", &n);
   somma = 0;
   while (n > 0)
   {
      somma = somma + n % 10;
      n = n / 10;
   }
   printf("%d\n", somma);
   return 0;
}
/*@end*/
