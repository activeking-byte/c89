/*@snip main*/
#include <stdio.h>
int main()
{
   int a, b, k, cont;

   scanf("%d %d", &a, &b);
   cont = 0;
   for (k = a; k <= b; k++)
   {
      if (k % 3 == 0)
         cont++;
   }
   printf("%d\n", cont);
   return 0;
}
/*@end*/
