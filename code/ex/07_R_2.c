/*@snip main*/
#include <stdio.h>
int main()
{
   int num, den, a, b, r, mcd;

   scanf("%d %d", &num, &den);
   a = num;
   b = den;
   while (b != 0)
   {
      r = a % b;
      a = b;
      b = r;
   }
   mcd = a;
   num = num / mcd;
   den = den / mcd;
   if (den == 1)
      printf("%d\n", num);
   else
      printf("%d/%d\n", num, den);
   return 0;
}
/*@end*/
