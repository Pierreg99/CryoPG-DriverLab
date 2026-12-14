#include "cryo/models.h"
#include <stdio.h>
#include <time.h>
int main(void){cryo_ring r={0};uint8_t in[64]={0},out[64];const unsigned loops=100000;clock_t begin=clock();if(begin==(clock_t)-1)return 1;for(unsigned i=0;i<loops;i++){in[0]=(uint8_t)i;if(cryo_ring_push(&r,in,sizeof(in))||cryo_ring_pop(&r,out,sizeof(out))||out[0]!=in[0])return 1;}clock_t end=clock();if(end==(clock_t)-1)return 1;printf("virtual ring: %u roundtrips, CPU seconds %.6f\n",loops,(double)(end-begin)/CLOCKS_PER_SEC);return 0;}
