/*@snip main*/
#include <stdio.h>
int main()
{
   int n, m, d, somma;

   scanf("%d", &n);
   m = n;
   somma = 0;
   while (m > 0)
   {
      d = m % 10;
      somma = somma + d * d * d;
      m = m / 10;
   }
   if (somma == n)
      printf("si\n");
   else
      printf("no\n");
   return 0;
}
/*@end*/
