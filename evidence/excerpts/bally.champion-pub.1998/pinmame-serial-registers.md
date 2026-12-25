# The serial registers in PinMAME

Literal lines of `src/wpc/sims/wpc/prelim/cp.c` (SHA-256 dd58a4a7c3b783a32eb8444194919fdb598fbcf2e21f88b338e90a35b55998d6) and of `src/machine/4094.c` (SHA-256 63676dde13818d9a3f27493c365609c90e6a2f1ac42f1c9ee8ed2b090fb72e66).

```c
static WRITE_HANDLER(parallel_0_out) {
  coreGlobals.lampMatrix[10] = coreGlobals.tmpLampMatrix[10] = data;
static WRITE_HANDLER(parallel_1_out) {
  coreGlobals.lampMatrix[8] = coreGlobals.tmpLampMatrix[8] = data;
static WRITE_HANDLER(parallel_2_out) {
  coreGlobals.lampMatrix[11] = coreGlobals.tmpLampMatrix[11] = data;
static WRITE_HANDLER(parallel_3_out) {
  coreGlobals.lampMatrix[9] = coreGlobals.tmpLampMatrix[9] = data;
static WRITE_HANDLER(qspin_0_out) {
  HC4094_data_w(2, data);
static WRITE_HANDLER(qspin_1_out) {
  HC4094_data_w(3, data);
    HC4094_data_w (0, GET_BIT6);
    HC4094_data_w (1, GET_BIT7);
```

```c
static void shift_data(int chipnum)
{
	hc4094[chipnum].shift_register = ((hc4094[chipnum].shift_register<<1) & 0xff) |
									 (hc4094[chipnum].data & 1);
```

The newest bit is bit 0, which on the chip is output 1. Bit 6 of the solenoid register is public 39, the DA line, and bit 7 is public 40, the DB line. Chip 0 is therefore U2 and publishes lamps 111 to 118, chip 2 is U3 with 121 to 128, chip 1 is U4 with 91 to 98 and chip 3 is U5 with 101 to 108, output 1 always at the address that ends in 1.
