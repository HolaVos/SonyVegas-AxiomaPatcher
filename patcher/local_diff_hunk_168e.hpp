#pragma once

/* local_diff_hunk_168e fixture 9c28263d78873cee */

#include <cstdint>

static const std::uint32_t local_diff_hunk_168e_mark = 0xec172f1cu;
template <int K134>
unsigned local_diff_hunk_168e_0001(unsigned n) {
    unsigned acc = static_cast<unsigned>(K134) + 26u;
    acc ^= 30619u;
    acc ^= 4516u;
    if ((n & 1u) == 1u) { acc += 1628u; } else { acc ^= 141u; }
    acc += (n + 2615u) ^ 30u;
    acc += (n + 3793u) ^ 9u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1136u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2834u; }
    if ((n & 4u) == 0u) { acc += 2267u; } else { acc ^= 59u; }
    acc ^= 19342u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 3301u; }
    acc ^= 5735u;
    if ((n & 8u) == 0u) { acc += 1289u; } else { acc ^= 147u; }
    acc ^= 27960u;
    acc ^= 8539u;
    /* step 0e33 */ acc = (acc << 1) ^ 1997u;
    acc += (n + 3094u) ^ 251u;
    /* step 2a27 */ acc = (acc << 1) ^ 2345u;
    acc ^= 56991u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2862u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 150u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 116u; }
    if ((n & 4u) == 4u) { acc += 3959u; } else { acc ^= 150u; }
    acc += (n + 2413u) ^ 210u;
    /* step 506b */ acc = (acc << 1) ^ 1534u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3266u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1860u; }
    /* step d6c0 */ acc = (acc << 1) ^ 1348u;
    acc += (n + 1108u) ^ 229u;
    /* step 0b0b */ acc = (acc << 1) ^ 973u;
    acc ^= 31965u;
    acc += (n + 1699u) ^ 168u;
    acc += (n + 2964u) ^ 228u;
    acc += (n + 3427u) ^ 8u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2842u; }
    if ((n & 4u) == 4u) { acc += 2323u; } else { acc ^= 209u; }
    acc += (n + 3125u) ^ 69u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2011u; }
    if ((n & 2u) == 0u) { acc += 443u; } else { acc ^= 252u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 284u; }
    acc += (n + 1953u) ^ 252u;
    if ((n & 8u) == 8u) { acc += 13u; } else { acc ^= 158u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 536u; }
    /* step 0e9c */ acc = (acc << 1) ^ 3693u;
    acc ^= 34579u;
    /* step eed5 */ acc = (acc << 1) ^ 2666u;
    /* step 53ba */ acc = (acc << 1) ^ 474u;
    acc ^= 13298u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3312u; }
    acc += (n + 1598u) ^ 163u;
    if ((n & 1u) == 0u) { acc += 105u; } else { acc ^= 31u; }
    acc += (n + 1477u) ^ 2u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1491u; }
    if ((n & 2u) == 2u) { acc += 3153u; } else { acc ^= 47u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1298u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1837u; }
    acc ^= 30292u;
    if ((n & 1u) == 1u) { acc += 1549u; } else { acc ^= 239u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2809u; }
    acc ^= 42098u;
    acc ^= 3629u;
    /* step b4b2 */ acc = (acc << 1) ^ 2580u;
    acc ^= 23993u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 1667u; }
    acc += (n + 396u) ^ 197u;
    acc ^= 31832u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 2019u; }
    acc ^= 33652u;
    acc += (n + 3642u) ^ 246u;
    /* step ade6 */ acc = (acc << 1) ^ 775u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1211u; }
    /* step 5e60 */ acc = (acc << 1) ^ 2328u;
    acc ^= 12770u;
    if ((n & 2u) == 0u) { acc += 3024u; } else { acc ^= 186u; }
    if ((n & 4u) == 4u) { acc += 3527u; } else { acc ^= 20u; }
    /* step d609 */ acc = (acc << 1) ^ 429u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3239u; }
    acc += (n + 656u) ^ 158u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2998u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3538u; }
    /* step 36cc */ acc = (acc << 1) ^ 1789u;
    /* step a4f8 */ acc = (acc << 1) ^ 2391u;
    acc ^= 25039u;
    /* step 20e5 */ acc = (acc << 1) ^ 2585u;
    /* step f652 */ acc = (acc << 1) ^ 3199u;
    if ((n & 1u) == 0u) { acc += 1108u; } else { acc ^= 26u; }
    /* step 8f8f */ acc = (acc << 1) ^ 2700u;
    acc ^= 61790u;
    if ((n & 2u) == 2u) { acc += 2586u; } else { acc ^= 180u; }
    acc += (n + 220u) ^ 132u;
    /* step 35c4 */ acc = (acc << 1) ^ 1733u;
    acc += (n + 1794u) ^ 238u;
    acc ^= 62120u;
    acc ^= 43866u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 740u; }
    acc ^= 26024u;
    if ((n & 8u) == 0u) { acc += 2696u; } else { acc ^= 62u; }
    acc ^= 10866u;
    if ((n & 8u) == 0u) { acc += 3429u; } else { acc ^= 25u; }
    /* step ab00 */ acc = (acc << 1) ^ 3494u;
    if ((n & 1u) == 0u) { acc += 1390u; } else { acc ^= 222u; }
    acc += (n + 3353u) ^ 49u;
    acc += (n + 2540u) ^ 252u;
    /* step 9fba */ acc = (acc << 1) ^ 71u;
    acc += (n + 2588u) ^ 148u;
    /* step 0c98 */ acc = (acc << 1) ^ 2763u;
    acc ^= 11629u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1530u; }
    acc += (n + 1685u) ^ 132u;
    if ((n & 4u) == 0u) { acc += 9u; } else { acc ^= 95u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1481u; }
    acc ^= 19131u;
    /* step ba0c */ acc = (acc << 1) ^ 1846u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1523u; }
    acc += (n + 2747u) ^ 67u;
    if ((n & 4u) == 0u) { acc += 2202u; } else { acc ^= 126u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 488u; }
    acc ^= 58091u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 525u; }
    if ((n & 8u) == 8u) { acc += 2170u; } else { acc ^= 74u; }
    /* step 2a10 */ acc = (acc << 1) ^ 2969u;
    acc ^= 29616u;
    acc ^= 41389u;
    acc += (n + 2162u) ^ 158u;
    /* step a56e */ acc = (acc << 1) ^ 1056u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 2402u; }
    acc ^= 38651u;
    /* step ff76 */ acc = (acc << 1) ^ 707u;
    acc ^= 5926u;
    acc ^= 27195u;
    if ((n & 2u) == 2u) { acc += 2917u; } else { acc ^= 48u; }
    if ((n & 1u) == 1u) { acc += 3017u; } else { acc ^= 166u; }
    if ((n & 8u) == 0u) { acc += 1162u; } else { acc ^= 143u; }
    acc ^= 43083u;
    acc ^= 27766u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 1889u; }
    acc += (n + 2283u) ^ 191u;
    if ((n & 8u) == 0u) { acc += 3374u; } else { acc ^= 134u; }
    acc ^= 39916u;
    acc += (n + 2365u) ^ 63u;
    acc ^= 43754u;
    acc += (n + 1186u) ^ 175u;
    acc += (n + 741u) ^ 76u;
    /* step 7796 */ acc = (acc << 1) ^ 1445u;
    /* step da1b */ acc = (acc << 1) ^ 1106u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2157u; }
    acc ^= 38245u;
    /* step a64f */ acc = (acc << 1) ^ 113u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 508u; }
    acc ^= 43962u;
    /* step 84e5 */ acc = (acc << 1) ^ 1029u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2621u; }
    /* step 5dce */ acc = (acc << 1) ^ 3947u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1376u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3855u; }
    acc += (n + 3658u) ^ 102u;
    if ((n & 8u) == 8u) { acc += 3975u; } else { acc ^= 67u; }
    /* step 00aa */ acc = (acc << 1) ^ 1843u;
    acc += (n + 1351u) ^ 34u;
    acc += (n + 2067u) ^ 98u;
    /* step a904 */ acc = (acc << 1) ^ 2967u;
    acc ^= 29217u;
    acc ^= 35657u;
    if ((n & 8u) == 8u) { acc += 560u; } else { acc ^= 251u; }
    if ((n & 4u) == 4u) { acc += 991u; } else { acc ^= 134u; }
    if ((n & 4u) == 0u) { acc += 131u; } else { acc ^= 176u; }
    acc ^= 24650u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3681u; }
    /* step ed88 */ acc = (acc << 1) ^ 3001u;
    if ((n & 8u) == 8u) { acc += 3975u; } else { acc ^= 47u; }
    acc += (n + 1239u) ^ 194u;
    acc ^= 59319u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1980u; }
    acc += (n + 866u) ^ 149u;
    if ((n & 2u) == 0u) { acc += 3366u; } else { acc ^= 93u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3883u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 900u; }
    acc += (n + 1637u) ^ 131u;
    acc += (n + 2022u) ^ 73u;
    acc ^= 40657u;
    /* step b5f5 */ acc = (acc << 1) ^ 2622u;
    acc += (n + 1979u) ^ 26u;
    /* step ac39 */ acc = (acc << 1) ^ 1465u;
    if ((n & 8u) == 0u) { acc += 3682u; } else { acc ^= 230u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3000u; }
    /* step 61e0 */ acc = (acc << 1) ^ 3365u;
    /* step 007f */ acc = (acc << 1) ^ 2165u;
    acc ^= 21548u;
    acc += (n + 149u) ^ 238u;
    acc ^= 19013u;
    acc += (n + 1336u) ^ 101u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 748u; }
    acc += (n + 3703u) ^ 199u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1630u; }
    /* step 3b28 */ acc = (acc << 1) ^ 2888u;
    /* step 4d9b */ acc = (acc << 1) ^ 412u;
    acc += (n + 2119u) ^ 73u;
    acc += (n + 3016u) ^ 137u;
    if ((n & 4u) == 4u) { acc += 1531u; } else { acc ^= 200u; }
    /* step 6ae3 */ acc = (acc << 1) ^ 2251u;
    if ((n & 1u) == 1u) { acc += 2281u; } else { acc ^= 172u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3884u; }
    acc ^= 6273u;
    if ((n & 1u) == 1u) { acc += 2374u; } else { acc ^= 232u; }
    acc += (n + 3736u) ^ 54u;
    acc ^= 36720u;
    acc ^= 25609u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 1276u; }
    acc += (n + 3620u) ^ 45u;
    if ((n & 2u) == 2u) { acc += 447u; } else { acc ^= 207u; }
    acc += (n + 341u) ^ 68u;
    acc ^= 3520u;
    acc ^= 28421u;
    acc ^= 51261u;
    acc += (n + 195u) ^ 213u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2964u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2964u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3466u; }
    acc += (n + 1868u) ^ 60u;
    acc += (n + 552u) ^ 237u;
    acc ^= 19007u;
    if ((n & 2u) == 0u) { acc += 2025u; } else { acc ^= 50u; }
    acc ^= 27963u;
    /* step 34f6 */ acc = (acc << 1) ^ 373u;
    /* step a774 */ acc = (acc << 1) ^ 3467u;
    acc += (n + 2504u) ^ 194u;
    acc ^= 16856u;
    /* step 3f9e */ acc = (acc << 1) ^ 662u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 755u; }
    acc ^= 9023u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 589u; }
    /* step 223d */ acc = (acc << 1) ^ 3525u;
    if ((n & 4u) == 0u) { acc += 111u; } else { acc ^= 111u; }
    acc += (n + 874u) ^ 192u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 184u; }
    acc ^= 42711u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 196u; }
    acc ^= 10551u;
    acc += (n + 1346u) ^ 228u;
    return acc;
}
static unsigned local_diff_hunk_168e_0002(unsigned n) {
    unsigned acc = 42105u;
    acc += (n + 1838u) ^ 199u;
    /* step e2c6 */ acc = (acc << 1) ^ 1292u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3703u; }
    if ((n & 1u) == 1u) { acc += 3895u; } else { acc ^= 45u; }
    acc += (n + 668u) ^ 108u;
    acc ^= 56975u;
    acc ^= 16213u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3702u; }
    /* step baff */ acc = (acc << 1) ^ 3629u;
    acc += (n + 647u) ^ 244u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1974u; }
    acc ^= 23024u;
    if ((n & 8u) == 8u) { acc += 296u; } else { acc ^= 166u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 2199u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3566u; }
    if ((n & 8u) == 0u) { acc += 671u; } else { acc ^= 32u; }
    /* step f81b */ acc = (acc << 1) ^ 2329u;
    acc ^= 48786u;
    if ((n & 8u) == 0u) { acc += 3236u; } else { acc ^= 189u; }
    acc += (n + 1383u) ^ 219u;
    acc ^= 24501u;
    acc += (n + 2292u) ^ 217u;
    acc ^= 39895u;
    /* step e529 */ acc = (acc << 1) ^ 659u;
    if ((n & 4u) == 0u) { acc += 973u; } else { acc ^= 251u; }
    if ((n & 4u) == 0u) { acc += 3337u; } else { acc ^= 182u; }
    acc ^= 375u;
    acc += (n + 1334u) ^ 177u;
    acc ^= 14269u;
    /* step 7842 */ acc = (acc << 1) ^ 1271u;
    acc ^= 28047u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 632u; }
    acc += (n + 1064u) ^ 168u;
    acc += (n + 2581u) ^ 27u;
    if ((n & 1u) == 0u) { acc += 338u; } else { acc ^= 69u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3185u; }
    if ((n & 8u) == 0u) { acc += 3178u; } else { acc ^= 25u; }
    acc += (n + 2891u) ^ 63u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2199u; }
    /* step 3b4c */ acc = (acc << 1) ^ 195u;
    if ((n & 2u) == 2u) { acc += 808u; } else { acc ^= 50u; }
    acc ^= 15672u;
    acc += (n + 2298u) ^ 162u;
    acc += (n + 523u) ^ 134u;
    acc ^= 16724u;
    if ((n & 2u) == 2u) { acc += 1605u; } else { acc ^= 48u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3886u; }
    if ((n & 4u) == 4u) { acc += 3262u; } else { acc ^= 126u; }
    acc ^= 36283u;
    /* step d9a1 */ acc = (acc << 1) ^ 2107u;
    /* step 7c0e */ acc = (acc << 1) ^ 3667u;
    if ((n & 4u) == 4u) { acc += 380u; } else { acc ^= 87u; }
    acc += (n + 1015u) ^ 38u;
    acc ^= 55269u;
    if ((n & 8u) == 0u) { acc += 455u; } else { acc ^= 191u; }
    /* step 8c83 */ acc = (acc << 1) ^ 1940u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1968u; }
    /* step 55fc */ acc = (acc << 1) ^ 1849u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 333u; }
    /* step d9f5 */ acc = (acc << 1) ^ 2306u;
    acc += (n + 3746u) ^ 164u;
    acc += (n + 3049u) ^ 79u;
    /* step 8892 */ acc = (acc << 1) ^ 2080u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3171u; }
    /* step 3ec4 */ acc = (acc << 1) ^ 539u;
    acc += (n + 974u) ^ 113u;
    if ((n & 1u) == 0u) { acc += 706u; } else { acc ^= 11u; }
    acc ^= 59313u;
    acc += (n + 2361u) ^ 224u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 871u; }
    acc ^= 57784u;
    acc += (n + 2385u) ^ 24u;
    acc += (n + 1511u) ^ 183u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 2783u; }
    acc += (n + 246u) ^ 47u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2605u; }
    acc ^= 21964u;
    /* step 1284 */ acc = (acc << 1) ^ 3700u;
    if ((n & 4u) == 4u) { acc += 2532u; } else { acc ^= 141u; }
    /* step 67f4 */ acc = (acc << 1) ^ 3010u;
    acc += (n + 43u) ^ 82u;
    acc += (n + 2987u) ^ 193u;
    acc ^= 3409u;
    if ((n & 8u) == 0u) { acc += 1557u; } else { acc ^= 78u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2343u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1684u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3143u; }
    /* step c404 */ acc = (acc << 1) ^ 3685u;
    acc ^= 45277u;
    acc += (n + 340u) ^ 202u;
    /* step 85ef */ acc = (acc << 1) ^ 2344u;
    if ((n & 4u) == 4u) { acc += 2864u; } else { acc ^= 10u; }
    acc += (n + 3461u) ^ 102u;
    /* step e61d */ acc = (acc << 1) ^ 1567u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 367u; }
    acc ^= 39408u;
    /* step f89b */ acc = (acc << 1) ^ 3635u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1843u; }
    /* step fd57 */ acc = (acc << 1) ^ 3637u;
    acc += (n + 3170u) ^ 126u;
    if ((n & 4u) == 0u) { acc += 1560u; } else { acc ^= 48u; }
    /* step 7975 */ acc = (acc << 1) ^ 2909u;
    if ((n & 1u) == 1u) { acc += 3549u; } else { acc ^= 47u; }
    acc ^= 29126u;
    acc += (n + 288u) ^ 22u;
    acc += (n + 182u) ^ 240u;
    /* step 975a */ acc = (acc << 1) ^ 3626u;
    /* step ed2f */ acc = (acc << 1) ^ 3252u;
    if ((n & 2u) == 0u) { acc += 2128u; } else { acc ^= 134u; }
    if ((n & 8u) == 8u) { acc += 3769u; } else { acc ^= 186u; }
    /* step 1c41 */ acc = (acc << 1) ^ 1112u;
    acc ^= 22881u;
    if ((n & 8u) == 8u) { acc += 2917u; } else { acc ^= 225u; }
    acc += (n + 1918u) ^ 185u;
    acc += (n + 3154u) ^ 254u;
    acc ^= 26740u;
    acc ^= 41224u;
    acc ^= 24902u;
    if ((n & 2u) == 0u) { acc += 1315u; } else { acc ^= 39u; }
    acc += (n + 2467u) ^ 250u;
    if ((n & 1u) == 1u) { acc += 3628u; } else { acc ^= 226u; }
    /* step db58 */ acc = (acc << 1) ^ 3898u;
    acc += (n + 2542u) ^ 231u;
    acc ^= 35378u;
    /* step 610f */ acc = (acc << 1) ^ 1302u;
    acc += (n + 3336u) ^ 90u;
    acc ^= 45641u;
    acc ^= 13842u;
    /* step 278d */ acc = (acc << 1) ^ 2246u;
    acc += (n + 683u) ^ 77u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1564u; }
    acc += (n + 3225u) ^ 235u;
    acc ^= 4055u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 2936u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 1062u; }
    if ((n & 1u) == 1u) { acc += 2837u; } else { acc ^= 141u; }
    acc ^= 26238u;
    acc ^= 50462u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 555u; }
    acc += (n + 3819u) ^ 201u;
    if ((n & 8u) == 0u) { acc += 463u; } else { acc ^= 233u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1189u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1190u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3643u; }
    /* step dc35 */ acc = (acc << 1) ^ 1549u;
    if ((n & 4u) == 0u) { acc += 2661u; } else { acc ^= 97u; }
    if ((n & 1u) == 1u) { acc += 3003u; } else { acc ^= 72u; }
    acc ^= 6643u;
    acc += (n + 1494u) ^ 88u;
    acc ^= 21735u;
    acc += (n + 2584u) ^ 70u;
    /* step 3aa4 */ acc = (acc << 1) ^ 2910u;
    acc += (n + 1922u) ^ 79u;
    /* step a81c */ acc = (acc << 1) ^ 3152u;
    acc ^= 47605u;
    acc ^= 13206u;
    if ((n & 1u) == 0u) { acc += 327u; } else { acc ^= 113u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 1772u; }
    acc ^= 4440u;
    /* step bf77 */ acc = (acc << 1) ^ 3384u;
    /* step add9 */ acc = (acc << 1) ^ 3010u;
    if ((n & 4u) == 4u) { acc += 2656u; } else { acc ^= 139u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3081u; }
    /* step 875e */ acc = (acc << 1) ^ 32u;
    acc ^= 40215u;
    if ((n & 4u) == 0u) { acc += 1120u; } else { acc ^= 104u; }
    acc ^= 45857u;
    /* step 90fd */ acc = (acc << 1) ^ 1028u;
    /* step 45f7 */ acc = (acc << 1) ^ 1087u;
    acc += (n + 174u) ^ 203u;
    if ((n & 8u) == 8u) { acc += 1953u; } else { acc ^= 52u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3070u; }
    if ((n & 1u) == 0u) { acc += 3757u; } else { acc ^= 187u; }
    acc += (n + 1874u) ^ 236u;
    if ((n & 2u) == 0u) { acc += 1966u; } else { acc ^= 143u; }
    /* step 418d */ acc = (acc << 1) ^ 538u;
    /* step f95a */ acc = (acc << 1) ^ 2747u;
    acc += (n + 1329u) ^ 111u;
    acc ^= 52203u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1662u; }
    if ((n & 2u) == 2u) { acc += 1386u; } else { acc ^= 175u; }
    acc += (n + 1603u) ^ 50u;
    acc += (n + 1600u) ^ 154u;
    acc += (n + 3946u) ^ 182u;
    acc += (n + 3163u) ^ 81u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3288u; }
    acc ^= 16089u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3085u; }
    acc += (n + 3754u) ^ 180u;
    acc ^= 29485u;
    if ((n & 4u) == 4u) { acc += 230u; } else { acc ^= 171u; }
    if ((n & 2u) == 0u) { acc += 2785u; } else { acc ^= 156u; }
    /* step 40fc */ acc = (acc << 1) ^ 877u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3550u; }
    if ((n & 8u) == 8u) { acc += 3012u; } else { acc ^= 65u; }
    acc += (n + 2311u) ^ 31u;
    acc ^= 57321u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 777u; }
    if ((n & 8u) == 0u) { acc += 2472u; } else { acc ^= 229u; }
    acc ^= 37431u;
    if ((n & 2u) == 0u) { acc += 107u; } else { acc ^= 232u; }
    acc += (n + 118u) ^ 234u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 885u; }
    acc += (n + 3264u) ^ 10u;
    acc += (n + 2689u) ^ 177u;
    /* step 01f8 */ acc = (acc << 1) ^ 3499u;
    acc ^= 33237u;
    if ((n & 4u) == 4u) { acc += 2902u; } else { acc ^= 187u; }
    if ((n & 4u) == 4u) { acc += 1028u; } else { acc ^= 138u; }
    /* step 1900 */ acc = (acc << 1) ^ 28u;
    acc ^= 48731u;
    acc += (n + 1574u) ^ 90u;
    /* step b3b3 */ acc = (acc << 1) ^ 2634u;
    acc ^= 31946u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 1090u; }
    acc += (n + 3612u) ^ 238u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2402u; }
    if ((n & 2u) == 2u) { acc += 797u; } else { acc ^= 44u; }
    if ((n & 8u) == 8u) { acc += 2478u; } else { acc ^= 38u; }
    acc ^= 60962u;
    acc += (n + 525u) ^ 8u;
    /* step f86a */ acc = (acc << 1) ^ 2567u;
    acc += (n + 777u) ^ 240u;
    /* step 582c */ acc = (acc << 1) ^ 334u;
    return acc;
}
template <int K104>
unsigned local_diff_hunk_168e_0003(unsigned n) {
    unsigned acc = static_cast<unsigned>(K104) + 69u;
    /* step 7838 */ acc = (acc << 1) ^ 1253u;
    acc ^= 66u;
    acc += (n + 3385u) ^ 206u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2548u; }
    acc += (n + 246u) ^ 90u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 584u; }
    acc += (n + 473u) ^ 195u;
    if ((n & 8u) == 0u) { acc += 3133u; } else { acc ^= 33u; }
    acc += (n + 2333u) ^ 23u;
    acc ^= 34384u;
    /* step 89ad */ acc = (acc << 1) ^ 2778u;
    acc += (n + 1863u) ^ 57u;
    acc += (n + 3676u) ^ 119u;
    acc += (n + 243u) ^ 27u;
    acc ^= 61510u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2444u; }
    /* step 481f */ acc = (acc << 1) ^ 3863u;
    /* step 8abe */ acc = (acc << 1) ^ 1527u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3954u; }
    if ((n & 1u) == 0u) { acc += 765u; } else { acc ^= 222u; }
    /* step 5c2b */ acc = (acc << 1) ^ 1260u;
    acc ^= 5991u;
    acc ^= 9058u;
    /* step 45a3 */ acc = (acc << 1) ^ 1427u;
    /* step 64e0 */ acc = (acc << 1) ^ 346u;
    /* step 14f5 */ acc = (acc << 1) ^ 2898u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1853u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1923u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3845u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3646u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 275u; }
    if ((n & 1u) == 0u) { acc += 3574u; } else { acc ^= 229u; }
    /* step d3fd */ acc = (acc << 1) ^ 1774u;
    /* step 9fe9 */ acc = (acc << 1) ^ 3902u;
    if ((n & 8u) == 0u) { acc += 2561u; } else { acc ^= 232u; }
    if ((n & 4u) == 4u) { acc += 2264u; } else { acc ^= 60u; }
    acc += (n + 517u) ^ 96u;
    acc += (n + 2367u) ^ 113u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 305u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 2276u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3799u; }
    acc += (n + 144u) ^ 64u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 88u; }
    /* step dc4b */ acc = (acc << 1) ^ 3596u;
    if ((n & 2u) == 0u) { acc += 2048u; } else { acc ^= 85u; }
    acc ^= 23585u;
    if ((n & 4u) == 0u) { acc += 1010u; } else { acc ^= 69u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 760u; }
    acc ^= 13920u;
    acc += (n + 603u) ^ 38u;
    if ((n & 1u) == 0u) { acc += 3771u; } else { acc ^= 111u; }
    acc += (n + 652u) ^ 220u;
    acc += (n + 1997u) ^ 27u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3002u; }
    acc += (n + 1748u) ^ 249u;
    acc += (n + 2199u) ^ 37u;
    acc ^= 1242u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1213u; }
    /* step 8861 */ acc = (acc << 1) ^ 3238u;
    acc += (n + 3099u) ^ 150u;
    /* step e053 */ acc = (acc << 1) ^ 3901u;
    acc ^= 9974u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 888u; }
    acc ^= 45383u;
    acc ^= 19546u;
    /* step cf86 */ acc = (acc << 1) ^ 1417u;
    if ((n & 1u) == 1u) { acc += 1105u; } else { acc ^= 86u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 2599u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 977u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2781u; }
    if ((n & 1u) == 1u) { acc += 2611u; } else { acc ^= 157u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 153u; }
    acc ^= 47020u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3269u; }
    /* step 7249 */ acc = (acc << 1) ^ 3542u;
    acc += (n + 575u) ^ 197u;
    /* step 9f83 */ acc = (acc << 1) ^ 2513u;
    /* step 34b4 */ acc = (acc << 1) ^ 2741u;
    acc += (n + 996u) ^ 164u;
    if ((n & 4u) == 4u) { acc += 3270u; } else { acc ^= 59u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 686u; }
    acc ^= 19612u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3202u; }
    if ((n & 8u) == 8u) { acc += 3226u; } else { acc ^= 74u; }
    acc ^= 40329u;
    /* step e21a */ acc = (acc << 1) ^ 2857u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 801u; }
    if ((n & 4u) == 4u) { acc += 2447u; } else { acc ^= 93u; }
    acc += (n + 2429u) ^ 118u;
    acc ^= 30904u;
    acc ^= 38573u;
    acc ^= 8884u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 93u; }
    /* step b057 */ acc = (acc << 1) ^ 2719u;
    acc += (n + 3107u) ^ 250u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 1525u; }
    acc ^= 25144u;
    /* step 6c01 */ acc = (acc << 1) ^ 2023u;
    acc ^= 18114u;
    if ((n & 8u) == 0u) { acc += 881u; } else { acc ^= 100u; }
    if ((n & 1u) == 0u) { acc += 2426u; } else { acc ^= 175u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2333u; }
    acc ^= 5827u;
    /* step 1c2a */ acc = (acc << 1) ^ 3726u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 350u; }
    acc += (n + 3316u) ^ 67u;
    acc += (n + 2603u) ^ 13u;
    acc ^= 4121u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1396u; }
    /* step 4e3b */ acc = (acc << 1) ^ 2231u;
    if ((n & 1u) == 1u) { acc += 3185u; } else { acc ^= 121u; }
    if ((n & 1u) == 1u) { acc += 3623u; } else { acc ^= 210u; }
    /* step d6a5 */ acc = (acc << 1) ^ 3279u;
    /* step 26c2 */ acc = (acc << 1) ^ 3013u;
    /* step 544f */ acc = (acc << 1) ^ 2918u;
    acc ^= 50741u;
    acc += (n + 1562u) ^ 16u;
    acc += (n + 968u) ^ 58u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 247u; }
    if ((n & 8u) == 8u) { acc += 1837u; } else { acc ^= 56u; }
    /* step 065c */ acc = (acc << 1) ^ 630u;
    acc ^= 21525u;
    if ((n & 2u) == 0u) { acc += 2514u; } else { acc ^= 25u; }
    acc += (n + 2867u) ^ 178u;
    /* step c1d2 */ acc = (acc << 1) ^ 2485u;
    acc += (n + 762u) ^ 46u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 515u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2976u; }
    if ((n & 2u) == 2u) { acc += 3152u; } else { acc ^= 143u; }
    acc += (n + 1948u) ^ 138u;
    acc ^= 8114u;
    acc += (n + 578u) ^ 114u;
    /* step f452 */ acc = (acc << 1) ^ 3659u;
    acc += (n + 901u) ^ 251u;
    acc += (n + 2817u) ^ 215u;
    if ((n & 4u) == 4u) { acc += 1149u; } else { acc ^= 111u; }
    if ((n & 2u) == 2u) { acc += 3436u; } else { acc ^= 100u; }
    acc ^= 32329u;
    if ((n & 2u) == 2u) { acc += 3985u; } else { acc ^= 183u; }
    if ((n & 2u) == 0u) { acc += 292u; } else { acc ^= 249u; }
    if ((n & 1u) == 1u) { acc += 3635u; } else { acc ^= 119u; }
    acc += (n + 2811u) ^ 217u;
    acc ^= 41851u;
    if ((n & 1u) == 0u) { acc += 1960u; } else { acc ^= 147u; }
    if ((n & 1u) == 1u) { acc += 2029u; } else { acc ^= 122u; }
    acc += (n + 652u) ^ 215u;
    /* step 7ca0 */ acc = (acc << 1) ^ 3696u;
    /* step 66c6 */ acc = (acc << 1) ^ 1645u;
    /* step a57e */ acc = (acc << 1) ^ 1235u;
    acc ^= 48602u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 2705u; }
    if ((n & 2u) == 2u) { acc += 2532u; } else { acc ^= 127u; }
    acc += (n + 2859u) ^ 3u;
    if ((n & 1u) == 0u) { acc += 3499u; } else { acc ^= 163u; }
    acc += (n + 690u) ^ 117u;
    acc += (n + 1947u) ^ 174u;
    acc ^= 23005u;
    /* step e87f */ acc = (acc << 1) ^ 953u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3777u; }
    if ((n & 2u) == 0u) { acc += 3075u; } else { acc ^= 61u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3121u; }
    acc ^= 14216u;
    if ((n & 8u) == 8u) { acc += 1783u; } else { acc ^= 130u; }
    acc += (n + 785u) ^ 74u;
    /* step ea8f */ acc = (acc << 1) ^ 1247u;
    /* step e4eb */ acc = (acc << 1) ^ 2140u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1859u; }
    if ((n & 1u) == 0u) { acc += 2229u; } else { acc ^= 92u; }
    if ((n & 1u) == 1u) { acc += 1292u; } else { acc ^= 111u; }
    acc += (n + 1587u) ^ 79u;
    if ((n & 2u) == 0u) { acc += 617u; } else { acc ^= 114u; }
    acc += (n + 2309u) ^ 171u;
    /* step 6a81 */ acc = (acc << 1) ^ 3760u;
    acc ^= 26520u;
    if ((n & 1u) == 1u) { acc += 1714u; } else { acc ^= 106u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 2985u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2853u; }
    acc += (n + 1072u) ^ 43u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 742u; }
    acc ^= 15339u;
    acc ^= 47041u;
    acc += (n + 502u) ^ 194u;
    acc ^= 62176u;
    acc += (n + 2463u) ^ 130u;
    /* step b503 */ acc = (acc << 1) ^ 2679u;
    /* step a463 */ acc = (acc << 1) ^ 2754u;
    acc += (n + 72u) ^ 159u;
    if ((n & 2u) == 2u) { acc += 982u; } else { acc ^= 242u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3706u; }
    acc ^= 4416u;
    acc ^= 24945u;
    if ((n & 4u) == 0u) { acc += 2087u; } else { acc ^= 191u; }
    if ((n & 4u) == 4u) { acc += 10u; } else { acc ^= 33u; }
    if ((n & 4u) == 4u) { acc += 1336u; } else { acc ^= 16u; }
    /* step 0e08 */ acc = (acc << 1) ^ 3648u;
    acc ^= 62964u;
    if ((n & 2u) == 0u) { acc += 1988u; } else { acc ^= 101u; }
    acc ^= 62677u;
    acc ^= 18888u;
    if ((n & 2u) == 0u) { acc += 479u; } else { acc ^= 4u; }
    if ((n & 2u) == 0u) { acc += 3215u; } else { acc ^= 147u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1439u; }
    acc ^= 50427u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3482u; }
    if ((n & 2u) == 2u) { acc += 3388u; } else { acc ^= 229u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1151u; }
    if ((n & 2u) == 0u) { acc += 1012u; } else { acc ^= 214u; }
    acc ^= 48376u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1023u; }
    acc += (n + 1199u) ^ 221u;
    if ((n & 4u) == 0u) { acc += 759u; } else { acc ^= 84u; }
    acc += (n + 721u) ^ 220u;
    acc ^= 4072u;
    acc ^= 45011u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 3396u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 398u; }
    acc += (n + 348u) ^ 67u;
    acc += (n + 236u) ^ 51u;
    acc ^= 60423u;
    if ((n & 4u) == 4u) { acc += 3426u; } else { acc ^= 179u; }
    acc += (n + 2696u) ^ 187u;
    /* step 8a92 */ acc = (acc << 1) ^ 2166u;
    acc += (n + 318u) ^ 249u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3675u; }
    /* step fb5b */ acc = (acc << 1) ^ 2498u;
    acc ^= 43427u;
    if ((n & 4u) == 4u) { acc += 2611u; } else { acc ^= 30u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 795u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2000u; }
    /* step df43 */ acc = (acc << 1) ^ 2200u;
    acc += (n + 1364u) ^ 29u;
    acc ^= 13057u;
    if ((n & 2u) == 0u) { acc += 3014u; } else { acc ^= 250u; }
    acc += (n + 623u) ^ 61u;
    acc ^= 26692u;
    if ((n & 1u) == 1u) { acc += 2155u; } else { acc ^= 182u; }
    /* step 9dc2 */ acc = (acc << 1) ^ 1260u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 1074u; }
    return acc;
}
template <int K40>
unsigned local_diff_hunk_168e_0004(unsigned n) {
    unsigned acc = static_cast<unsigned>(K40) + 16u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3284u; }
    if ((n & 8u) == 0u) { acc += 943u; } else { acc ^= 80u; }
    acc ^= 25881u;
    acc ^= 49164u;
    acc ^= 37128u;
    /* step ab90 */ acc = (acc << 1) ^ 2980u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 586u; }
    acc ^= 56514u;
    acc ^= 64477u;
    if ((n & 4u) == 4u) { acc += 2621u; } else { acc ^= 64u; }
    /* step 9575 */ acc = (acc << 1) ^ 424u;
    acc ^= 56049u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2215u; }
    if ((n & 4u) == 0u) { acc += 1790u; } else { acc ^= 36u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 748u; }
    acc ^= 31855u;
    if ((n & 8u) == 0u) { acc += 806u; } else { acc ^= 209u; }
    /* step 7ec0 */ acc = (acc << 1) ^ 1615u;
    acc ^= 20490u;
    acc += (n + 3391u) ^ 22u;
    /* step 87ea */ acc = (acc << 1) ^ 2160u;
    acc += (n + 641u) ^ 69u;
    if ((n & 4u) == 4u) { acc += 1787u; } else { acc ^= 154u; }
    acc += (n + 824u) ^ 93u;
    /* step f7a9 */ acc = (acc << 1) ^ 102u;
    if ((n & 4u) == 4u) { acc += 712u; } else { acc ^= 254u; }
    if ((n & 4u) == 4u) { acc += 3912u; } else { acc ^= 90u; }
    acc ^= 35311u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3618u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 660u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1395u; }
    /* step f2f9 */ acc = (acc << 1) ^ 2241u;
    /* step 2b55 */ acc = (acc << 1) ^ 3964u;
    acc += (n + 535u) ^ 233u;
    acc += (n + 1149u) ^ 159u;
    acc += (n + 3667u) ^ 110u;
    acc += (n + 3218u) ^ 121u;
    acc += (n + 2752u) ^ 189u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3507u; }
    /* step 5270 */ acc = (acc << 1) ^ 2135u;
    /* step c584 */ acc = (acc << 1) ^ 3752u;
    if ((n & 8u) == 8u) { acc += 1363u; } else { acc ^= 150u; }
    if ((n & 4u) == 0u) { acc += 2307u; } else { acc ^= 100u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1842u; }
    acc += (n + 2163u) ^ 154u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1319u; }
    acc ^= 29269u;
    if ((n & 2u) == 0u) { acc += 1273u; } else { acc ^= 67u; }
    /* step c2f5 */ acc = (acc << 1) ^ 880u;
    acc += (n + 729u) ^ 69u;
    acc += (n + 683u) ^ 159u;
    /* step d59f */ acc = (acc << 1) ^ 1748u;
    if ((n & 4u) == 4u) { acc += 3844u; } else { acc ^= 115u; }
    acc ^= 41604u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3595u; }
    acc += (n + 3050u) ^ 50u;
    if ((n & 2u) == 2u) { acc += 2412u; } else { acc ^= 114u; }
    acc ^= 41699u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2126u; }
    acc ^= 26496u;
    /* step fb7d */ acc = (acc << 1) ^ 3786u;
    /* step 8beb */ acc = (acc << 1) ^ 295u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 379u; }
    if ((n & 4u) == 4u) { acc += 2812u; } else { acc ^= 12u; }
    if ((n & 4u) == 0u) { acc += 2878u; } else { acc ^= 142u; }
    acc ^= 59185u;
    if ((n & 1u) == 0u) { acc += 2047u; } else { acc ^= 159u; }
    acc += (n + 1043u) ^ 207u;
    if ((n & 4u) == 0u) { acc += 833u; } else { acc ^= 96u; }
    acc ^= 45273u;
    if ((n & 8u) == 0u) { acc += 2351u; } else { acc ^= 149u; }
    acc += (n + 2295u) ^ 127u;
    acc ^= 33808u;
    /* step 1b26 */ acc = (acc << 1) ^ 1817u;
    acc ^= 60435u;
    /* step 67ca */ acc = (acc << 1) ^ 454u;
    if ((n & 8u) == 8u) { acc += 203u; } else { acc ^= 98u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 895u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 895u; }
    acc ^= 33699u;
    /* step 4247 */ acc = (acc << 1) ^ 1208u;
    /* step 4218 */ acc = (acc << 1) ^ 2457u;
    /* step 9e02 */ acc = (acc << 1) ^ 2842u;
    acc ^= 5360u;
    acc += (n + 3935u) ^ 206u;
    if ((n & 4u) == 4u) { acc += 19u; } else { acc ^= 154u; }
    acc ^= 16238u;
    acc ^= 3975u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 295u; }
    acc ^= 34991u;
    if ((n & 8u) == 0u) { acc += 326u; } else { acc ^= 245u; }
    if ((n & 2u) == 0u) { acc += 1534u; } else { acc ^= 64u; }
    acc += (n + 3265u) ^ 58u;
    /* step 160c */ acc = (acc << 1) ^ 335u;
    /* step f92f */ acc = (acc << 1) ^ 1054u;
    acc += (n + 2741u) ^ 218u;
    if ((n & 1u) == 0u) { acc += 1161u; } else { acc ^= 45u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3829u; }
    acc += (n + 3464u) ^ 94u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2463u; }
    acc ^= 40967u;
    /* step 412a */ acc = (acc << 1) ^ 3902u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2791u; }
    /* step 7545 */ acc = (acc << 1) ^ 1967u;
    acc ^= 64056u;
    if ((n & 4u) == 0u) { acc += 1974u; } else { acc ^= 202u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 2043u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 876u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1312u; }
    if ((n & 8u) == 0u) { acc += 2138u; } else { acc ^= 146u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 1960u; }
    acc += (n + 1665u) ^ 73u;
    acc += (n + 3236u) ^ 6u;
    /* step e6a0 */ acc = (acc << 1) ^ 1704u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3577u; }
    /* step 4bdf */ acc = (acc << 1) ^ 3014u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3381u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 2059u; }
    if ((n & 1u) == 0u) { acc += 2390u; } else { acc ^= 199u; }
    acc += (n + 2631u) ^ 49u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 2675u; }
    if ((n & 4u) == 4u) { acc += 2235u; } else { acc ^= 77u; }
    acc += (n + 895u) ^ 35u;
    acc ^= 34183u;
    /* step ed55 */ acc = (acc << 1) ^ 3916u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2091u; }
    acc += (n + 1556u) ^ 179u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3893u; }
    if ((n & 1u) == 1u) { acc += 586u; } else { acc ^= 96u; }
    /* step 0b4e */ acc = (acc << 1) ^ 1128u;
    if ((n & 4u) == 4u) { acc += 1014u; } else { acc ^= 15u; }
    acc += (n + 1530u) ^ 188u;
    /* step babf */ acc = (acc << 1) ^ 2054u;
    if ((n & 1u) == 0u) { acc += 3526u; } else { acc ^= 120u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1485u; }
    acc += (n + 3090u) ^ 48u;
    /* step 5cd7 */ acc = (acc << 1) ^ 437u;
    if ((n & 2u) == 0u) { acc += 3225u; } else { acc ^= 195u; }
    acc += (n + 1646u) ^ 69u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 2544u; }
    acc += (n + 580u) ^ 39u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3612u; }
    acc ^= 6372u;
    /* step 3df0 */ acc = (acc << 1) ^ 3523u;
    /* step d2c9 */ acc = (acc << 1) ^ 1360u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 999u; }
    /* step 4f5a */ acc = (acc << 1) ^ 1563u;
    /* step 9321 */ acc = (acc << 1) ^ 1546u;
    /* step 2e67 */ acc = (acc << 1) ^ 2874u;
    if ((n & 8u) == 8u) { acc += 2563u; } else { acc ^= 45u; }
    /* step 2f50 */ acc = (acc << 1) ^ 2998u;
    if ((n & 1u) == 0u) { acc += 2408u; } else { acc ^= 3u; }
    if ((n & 4u) == 0u) { acc += 855u; } else { acc ^= 39u; }
    acc += (n + 3874u) ^ 130u;
    acc ^= 15186u;
    acc += (n + 2635u) ^ 62u;
    if ((n & 2u) == 0u) { acc += 1799u; } else { acc ^= 194u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2036u; }
    acc ^= 63061u;
    acc += (n + 3543u) ^ 35u;
    /* step 2373 */ acc = (acc << 1) ^ 2366u;
    if ((n & 1u) == 1u) { acc += 938u; } else { acc ^= 134u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 603u; }
    acc += (n + 1530u) ^ 7u;
    acc ^= 40260u;
    acc ^= 49241u;
    acc += (n + 2443u) ^ 232u;
    acc += (n + 1622u) ^ 145u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2188u; }
    /* step 7671 */ acc = (acc << 1) ^ 1066u;
    acc += (n + 2893u) ^ 30u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 628u; }
    acc += (n + 3665u) ^ 168u;
    if ((n & 4u) == 0u) { acc += 3493u; } else { acc ^= 191u; }
    acc ^= 13382u;
    acc ^= 30749u;
    if ((n & 8u) == 0u) { acc += 918u; } else { acc ^= 45u; }
    acc ^= 26892u;
    /* step 3b8e */ acc = (acc << 1) ^ 1899u;
    if ((n & 1u) == 0u) { acc += 184u; } else { acc ^= 16u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1793u; }
    if ((n & 2u) == 2u) { acc += 1733u; } else { acc ^= 73u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3313u; }
    /* step d26f */ acc = (acc << 1) ^ 1222u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3624u; }
    acc ^= 29581u;
    acc += (n + 3076u) ^ 200u;
    if ((n & 2u) == 0u) { acc += 2047u; } else { acc ^= 100u; }
    acc += (n + 337u) ^ 33u;
    if ((n & 4u) == 4u) { acc += 207u; } else { acc ^= 104u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 964u; }
    if ((n & 4u) == 4u) { acc += 491u; } else { acc ^= 52u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1871u; }
    acc += (n + 2681u) ^ 192u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2635u; }
    if ((n & 4u) == 4u) { acc += 1945u; } else { acc ^= 245u; }
    acc ^= 62859u;
    if ((n & 1u) == 0u) { acc += 1118u; } else { acc ^= 11u; }
    acc ^= 23272u;
    /* step ef08 */ acc = (acc << 1) ^ 1184u;
    acc ^= 58295u;
    acc += (n + 751u) ^ 6u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2135u; }
    /* step a111 */ acc = (acc << 1) ^ 3137u;
    acc ^= 30849u;
    acc ^= 31502u;
    acc ^= 26374u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1432u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3625u; }
    acc ^= 4352u;
    acc ^= 64010u;
    acc ^= 30413u;
    if ((n & 4u) == 0u) { acc += 1924u; } else { acc ^= 113u; }
    acc += (n + 1798u) ^ 91u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 2764u; }
    /* step 3f96 */ acc = (acc << 1) ^ 1349u;
    /* step ecce */ acc = (acc << 1) ^ 3790u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1836u; }
    acc ^= 402u;
    if ((n & 8u) == 8u) { acc += 2779u; } else { acc ^= 78u; }
    acc ^= 62375u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3417u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2145u; }
    acc += (n + 2443u) ^ 200u;
    if ((n & 4u) == 0u) { acc += 1675u; } else { acc ^= 48u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3022u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2660u; }
    if ((n & 1u) == 1u) { acc += 282u; } else { acc ^= 114u; }
    acc ^= 42762u;
    acc += (n + 583u) ^ 100u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3171u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2151u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 635u; }
    if ((n & 8u) == 0u) { acc += 2841u; } else { acc ^= 233u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1314u; }
    /* step ac60 */ acc = (acc << 1) ^ 1217u;
    if ((n & 4u) == 4u) { acc += 1831u; } else { acc ^= 31u; }
    /* step 8260 */ acc = (acc << 1) ^ 3726u;
    return acc;
}
class local_diff_hunk_168e_0005 {
 public:
    explicit local_diff_hunk_168e_0005(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 665u;
        acc ^= 43253u;
        acc ^= 52247u;
        acc += (n + 1446u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1859u; }
        acc ^= 31492u;
        acc ^= 1783u;
        acc += (n + 1598u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 28u; }
        if ((n & 7u) == 0u) { acc ^= 1565u; }
        acc ^= 61286u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 998u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2541u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1986u; }
        acc ^= 35291u;
        acc += (n + 1903u) ^ seed_;
        acc ^= 29506u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2580u; }
        if ((n & 7u) == 1u) { acc ^= 500u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1102u; }
        acc += (n + 645u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 1500u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2831u; }
        acc ^= 51612u;
        acc += (n + 1081u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 772u; }
        acc ^= 48289u;
        acc ^= 19403u;
        acc ^= 29468u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 363u; }
        acc ^= 16662u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1754u; }
        acc ^= 46374u;
        if ((n & 7u) == 6u) { acc ^= 368u; }
        acc += (n + 302u) ^ seed_;
        acc ^= 26523u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2494u; }
        if ((n & 7u) == 1u) { acc ^= 1992u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 404u; }
        acc += (n + 983u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 1138u; }
        acc += (n + 2616u) ^ seed_;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 884u; }
        acc ^= 35815u;
        acc += (n + 555u) ^ seed_;
        acc ^= 3657u;
        acc += (n + 554u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 853u; }
        acc ^= 6944u;
        acc += (n + 472u) ^ seed_;
        acc += (n + 2796u) ^ seed_;
        acc ^= 13205u;
        acc += (n + 165u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 2604u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1196u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 937u; }
        acc ^= 5468u;
        acc += (n + 29u) ^ seed_;
        acc += (n + 145u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 359u; }
        acc += (n + 1209u) ^ seed_;
        acc ^= 42112u;
        acc += (n + 2731u) ^ seed_;
        acc ^= 21024u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1216u; }
        acc ^= 51725u;
        acc += (n + 308u) ^ seed_;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2689u; }
        if ((n & 7u) == 1u) { acc ^= 313u; }
        if ((n & 7u) == 5u) { acc ^= 1644u; }
        acc ^= 4557u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2871u; }
        if ((n & 7u) == 6u) { acc ^= 1336u; }
        acc ^= 40727u;
        if ((n & 7u) == 4u) { acc ^= 611u; }
        if ((n & 7u) == 2u) { acc ^= 2356u; }
        if ((n & 7u) == 6u) { acc ^= 477u; }
        acc ^= 23608u;
        if ((n & 7u) == 3u) { acc ^= 2044u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2403u; }
        if ((n & 7u) == 2u) { acc ^= 69u; }
        if ((n & 7u) == 6u) { acc ^= 1007u; }
        if ((n & 7u) == 5u) { acc ^= 1514u; }
        acc ^= 18156u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 986u; }
        acc += (n + 1522u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 2175u; }
        if ((n & 7u) == 4u) { acc ^= 2060u; }
        acc += (n + 491u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 790u; }
        acc ^= 21057u;
        acc += (n + 2867u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 2629u; }
        acc ^= 3151u;
        if ((n & 7u) == 3u) { acc ^= 244u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2979u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2901u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2582u; }
        acc += (n + 1558u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 960u; }
        acc += (n + 2470u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 2522u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1064u; }
        acc += (n + 2578u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2332u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2u; }
        acc += (n + 832u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1199u; }
        acc += (n + 2581u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 179u; }
        acc += (n + 2880u) ^ seed_;
        acc ^= 55597u;
        acc += (n + 254u) ^ seed_;
        acc += (n + 1717u) ^ seed_;
        acc += (n + 1131u) ^ seed_;
        acc ^= 22871u;
        if ((n & 7u) == 2u) { acc ^= 1539u; }
        acc += (n + 1351u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1224u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1801u; }
        acc += (n + 294u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 2896u; }
        if ((n & 7u) == 3u) { acc ^= 2378u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2904u; }
        if ((n & 7u) == 1u) { acc ^= 1016u; }
        acc ^= 11431u;
        acc ^= 15508u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 905u; }
        acc += (n + 2399u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 1124u; }
        acc += (n + 1213u) ^ seed_;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2079u; }
        acc += (n + 687u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1159u; }
        if ((n & 7u) == 3u) { acc ^= 1346u; }
        acc ^= 39849u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1055u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1549u; }
        if ((n & 7u) == 4u) { acc ^= 1537u; }
        if ((n & 7u) == 4u) { acc ^= 667u; }
        if ((n & 7u) == 6u) { acc ^= 2436u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1652u; }
        if ((n & 7u) == 2u) { acc ^= 2450u; }
        if ((n & 7u) == 4u) { acc ^= 2253u; }
        acc += (n + 1510u) ^ seed_;
        acc ^= 15995u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1570u; }
        if ((n & 7u) == 6u) { acc ^= 799u; }
        if ((n & 7u) == 1u) { acc ^= 1609u; }
        if ((n & 7u) == 5u) { acc ^= 286u; }
        acc += (n + 341u) ^ seed_;
        acc += (n + 2802u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2285u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1489u; }
        acc ^= 62716u;
        acc ^= 64966u;
        if ((n & 7u) == 2u) { acc ^= 417u; }
        acc += (n + 2659u) ^ seed_;
        acc ^= 22218u;
        if ((n & 7u) == 4u) { acc ^= 1460u; }
        if ((n & 7u) == 1u) { acc ^= 895u; }
        acc ^= 32442u;
        if ((n & 7u) == 4u) { acc ^= 128u; }
        acc ^= 5582u;
        if ((n & 7u) == 3u) { acc ^= 1816u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 257u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1774u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1172u; }
        acc += (n + 1011u) ^ seed_;
        acc ^= 35224u;
        if ((n & 7u) == 1u) { acc ^= 1757u; }
        if ((n & 7u) == 1u) { acc ^= 2179u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 243u; }
        acc += (n + 383u) ^ seed_;
        acc += (n + 2925u) ^ seed_;
        acc ^= 42596u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1552u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 3u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1379u; }
        acc ^= 57430u;
        if ((n & 7u) == 1u) { acc ^= 1569u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1364u; }
        if ((n & 7u) == 6u) { acc ^= 1114u; }
        acc += (n + 2235u) ^ seed_;
        acc += (n + 1872u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 305u; }
        acc += (n + 2216u) ^ seed_;
        acc += (n + 1672u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 1038u; }
        acc += (n + 44u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 341u; }
        acc ^= 8536u;
        if ((n & 7u) == 3u) { acc ^= 919u; }
        acc += (n + 2321u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1049u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 645u; }
        if ((n & 7u) == 2u) { acc ^= 2135u; }
        acc += (n + 2796u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2182u; }
        acc ^= 21499u;
        acc += (n + 435u) ^ seed_;
        acc += (n + 2908u) ^ seed_;
        return acc;
    }
 private:
    unsigned seed_;
};
static unsigned local_diff_hunk_168e_0006(unsigned n) {
    unsigned acc = 41736u;
    /* step a1b4 */ acc = (acc << 1) ^ 1083u;
    if ((n & 4u) == 0u) { acc += 1805u; } else { acc ^= 144u; }
    acc += (n + 3855u) ^ 229u;
    acc += (n + 3818u) ^ 15u;
    if ((n & 4u) == 4u) { acc += 3553u; } else { acc ^= 237u; }
    acc += (n + 1551u) ^ 168u;
    /* step 981e */ acc = (acc << 1) ^ 2076u;
    if ((n & 8u) == 0u) { acc += 1946u; } else { acc ^= 80u; }
    acc ^= 14930u;
    if ((n & 4u) == 0u) { acc += 2755u; } else { acc ^= 176u; }
    acc ^= 15471u;
    acc += (n + 797u) ^ 177u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3788u; }
    acc ^= 21054u;
    acc += (n + 695u) ^ 204u;
    acc += (n + 2877u) ^ 30u;
    if ((n & 1u) == 0u) { acc += 2664u; } else { acc ^= 185u; }
    acc += (n + 1309u) ^ 226u;
    acc ^= 47089u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2603u; }
    if ((n & 1u) == 1u) { acc += 2733u; } else { acc ^= 196u; }
    acc += (n + 647u) ^ 184u;
    acc ^= 57233u;
    /* step 4f9d */ acc = (acc << 1) ^ 717u;
    if ((n & 8u) == 8u) { acc += 1795u; } else { acc ^= 83u; }
    acc ^= 58852u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3686u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2473u; }
    /* step ad5a */ acc = (acc << 1) ^ 3574u;
    /* step 159e */ acc = (acc << 1) ^ 1895u;
    acc ^= 32946u;
    /* step 6fe0 */ acc = (acc << 1) ^ 889u;
    if ((n & 1u) == 1u) { acc += 1372u; } else { acc ^= 162u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 336u; }
    /* step 7889 */ acc = (acc << 1) ^ 2132u;
    acc ^= 15190u;
    if ((n & 1u) == 1u) { acc += 1304u; } else { acc ^= 34u; }
    acc ^= 926u;
    if ((n & 4u) == 0u) { acc += 2272u; } else { acc ^= 200u; }
    if ((n & 8u) == 8u) { acc += 2973u; } else { acc ^= 167u; }
    acc += (n + 2808u) ^ 173u;
    acc ^= 35989u;
    acc += (n + 7u) ^ 182u;
    if ((n & 8u) == 0u) { acc += 1588u; } else { acc ^= 141u; }
    acc += (n + 2548u) ^ 219u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2148u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1281u; }
    acc += (n + 763u) ^ 46u;
    if ((n & 8u) == 8u) { acc += 3337u; } else { acc ^= 83u; }
    acc += (n + 1363u) ^ 92u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 2350u; }
    acc ^= 74u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1223u; }
    /* step 97e2 */ acc = (acc << 1) ^ 3438u;
    if ((n & 2u) == 2u) { acc += 3782u; } else { acc ^= 216u; }
    if ((n & 2u) == 2u) { acc += 752u; } else { acc ^= 21u; }
    if ((n & 8u) == 8u) { acc += 3969u; } else { acc ^= 165u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 294u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2777u; }
    acc += (n + 1784u) ^ 220u;
    acc += (n + 2173u) ^ 8u;
    /* step c281 */ acc = (acc << 1) ^ 31u;
    if ((n & 1u) == 1u) { acc += 3860u; } else { acc ^= 155u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3242u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 324u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1859u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2600u; }
    acc += (n + 444u) ^ 120u;
    acc += (n + 982u) ^ 127u;
    /* step 2b64 */ acc = (acc << 1) ^ 3494u;
    acc ^= 35079u;
    acc += (n + 2042u) ^ 79u;
    acc ^= 6730u;
    /* step 62aa */ acc = (acc << 1) ^ 3782u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1114u; }
    /* step 595b */ acc = (acc << 1) ^ 1789u;
    acc ^= 24796u;
    acc += (n + 468u) ^ 214u;
    if ((n & 1u) == 0u) { acc += 2273u; } else { acc ^= 133u; }
    /* step fa79 */ acc = (acc << 1) ^ 819u;
    /* step d76c */ acc = (acc << 1) ^ 2983u;
    acc += (n + 1724u) ^ 41u;
    /* step f9b2 */ acc = (acc << 1) ^ 2102u;
    acc ^= 44197u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3658u; }
    if ((n & 2u) == 0u) { acc += 2113u; } else { acc ^= 42u; }
    return acc;
}
class local_diff_hunk_168e_0007 {
 public:
    explicit local_diff_hunk_168e_0007(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 353u;
        acc ^= 931u;
        acc ^= 35438u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 582u; }
        acc ^= 12509u;
        acc += (n + 1672u) ^ seed_;
        acc += (n + 8u) ^ seed_;
        acc += (n + 2854u) ^ seed_;
        acc ^= 7096u;
        acc += (n + 2088u) ^ seed_;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1008u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 110u; }
        acc ^= 15613u;
        if ((n & 7u) == 5u) { acc ^= 1673u; }
        if ((n & 7u) == 4u) { acc ^= 1189u; }
        if ((n & 7u) == 0u) { acc ^= 2204u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1869u; }
        if ((n & 7u) == 2u) { acc ^= 2440u; }
        acc ^= 53231u;
        acc += (n + 524u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2647u; }
        if ((n & 7u) == 3u) { acc ^= 147u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1887u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2929u; }
        if ((n & 7u) == 3u) { acc ^= 486u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2681u; }
        if ((n & 7u) == 2u) { acc ^= 2212u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2525u; }
        if ((n & 7u) == 4u) { acc ^= 1369u; }
        acc += (n + 1420u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 1421u; }
        if ((n & 7u) == 3u) { acc ^= 1822u; }
        if ((n & 7u) == 3u) { acc ^= 344u; }
        acc += (n + 1607u) ^ seed_;
        acc += (n + 1282u) ^ seed_;
        acc ^= 7592u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 588u; }
        if ((n & 7u) == 2u) { acc ^= 992u; }
        acc ^= 50847u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1101u; }
        acc += (n + 657u) ^ seed_;
        acc += (n + 1526u) ^ seed_;
        acc += (n + 811u) ^ seed_;
        acc ^= 32063u;
        acc += (n + 2284u) ^ seed_;
        acc += (n + 36u) ^ seed_;
        acc += (n + 2295u) ^ seed_;
        acc += (n + 610u) ^ seed_;
        acc += (n + 859u) ^ seed_;
        acc += (n + 2395u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 134u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1036u; }
        if ((n & 7u) == 5u) { acc ^= 1267u; }
        if ((n & 7u) == 3u) { acc ^= 2884u; }
        acc += (n + 730u) ^ seed_;
        acc ^= 13383u;
        acc += (n + 1719u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 842u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 48u; }
        acc += (n + 952u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 2105u; }
        acc += (n + 309u) ^ seed_;
        acc += (n + 995u) ^ seed_;
        acc += (n + 346u) ^ seed_;
        acc ^= 57079u;
        if ((n & 7u) == 4u) { acc ^= 828u; }
        acc ^= 38294u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1430u; }
        acc ^= 41368u;
        acc ^= 46913u;
        if ((n & 7u) == 5u) { acc ^= 2477u; }
        acc += (n + 1919u) ^ seed_;
        acc ^= 9517u;
        if ((n & 7u) == 5u) { acc ^= 916u; }
        acc += (n + 1112u) ^ seed_;
        acc += (n + 804u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1371u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2212u; }
        if ((n & 7u) == 6u) { acc ^= 1359u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2470u; }
        acc ^= 21364u;
        if ((n & 7u) == 0u) { acc ^= 759u; }
        if ((n & 7u) == 4u) { acc ^= 1609u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 378u; }
        if ((n & 7u) == 1u) { acc ^= 1419u; }
        acc += (n + 1529u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 111u; }
        acc += (n + 2967u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 309u; }
        if ((n & 7u) == 6u) { acc ^= 75u; }
        if ((n & 7u) == 1u) { acc ^= 218u; }
        acc ^= 50155u;
        if ((n & 7u) == 6u) { acc ^= 2778u; }
        acc ^= 17020u;
        acc ^= 15547u;
        acc += (n + 2450u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 2514u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 309u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 991u; }
        acc += (n + 900u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 1698u; }
        acc ^= 27414u;
        if ((n & 7u) == 4u) { acc ^= 1240u; }
        acc += (n + 1688u) ^ seed_;
        acc += (n + 2835u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 435u; }
        if ((n & 7u) == 3u) { acc ^= 2886u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 526u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1759u; }
        acc ^= 6589u;
        acc += (n + 2611u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2696u; }
        if ((n & 7u) == 5u) { acc ^= 2601u; }
        acc ^= 51839u;
        if ((n & 7u) == 1u) { acc ^= 134u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2691u; }
        if ((n & 7u) == 5u) { acc ^= 670u; }
        acc += (n + 1597u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1830u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 858u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 633u; }
        if ((n & 7u) == 0u) { acc ^= 736u; }
        if ((n & 7u) == 3u) { acc ^= 1700u; }
        acc += (n + 807u) ^ seed_;
        acc += (n + 2248u) ^ seed_;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1457u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1199u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 47u; }
        if ((n & 7u) == 0u) { acc ^= 2514u; }
        acc ^= 294u;
        acc += (n + 252u) ^ seed_;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1461u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 961u; }
        acc += (n + 721u) ^ seed_;
        acc += (n + 1311u) ^ seed_;
        acc ^= 13864u;
        if ((n & 7u) == 5u) { acc ^= 176u; }
        acc ^= 47539u;
        acc += (n + 2842u) ^ seed_;
        acc += (n + 766u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 1447u; }
        acc ^= 14102u;
        acc ^= 38794u;
        acc += (n + 1728u) ^ seed_;
        acc += (n + 1061u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 1211u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 892u; }
        acc ^= 17858u;
        if ((n & 7u) == 3u) { acc ^= 487u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 710u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2226u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2243u; }
        if ((n & 7u) == 3u) { acc ^= 1519u; }
        acc ^= 43733u;
        acc ^= 54844u;
        if ((n & 7u) == 2u) { acc ^= 2452u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2340u; }
        acc += (n + 2273u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 1478u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2691u; }
        if ((n & 7u) == 1u) { acc ^= 1084u; }
        acc ^= 25970u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1699u; }
        if ((n & 7u) == 0u) { acc ^= 269u; }
        acc ^= 4981u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 885u; }
        return acc;
    }
 private:
    unsigned seed_;
};
class local_diff_hunk_168e_0008 {
 public:
    explicit local_diff_hunk_168e_0008(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 39u;
        acc += (n + 2904u) ^ seed_;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2091u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1672u; }
        acc += (n + 960u) ^ seed_;
        acc ^= 52483u;
        acc += (n + 1184u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 2526u; }
        acc += (n + 1356u) ^ seed_;
        acc += (n + 1010u) ^ seed_;
        acc += (n + 2065u) ^ seed_;
        acc ^= 46018u;
        if ((n & 7u) == 0u) { acc ^= 814u; }
        if ((n & 7u) == 0u) { acc ^= 2780u; }
        acc += (n + 863u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2314u; }
        acc ^= 2289u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2628u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1999u; }
        acc += (n + 411u) ^ seed_;
        acc += (n + 2195u) ^ seed_;
        acc += (n + 2182u) ^ seed_;
        acc ^= 3962u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2846u; }
        acc ^= 23650u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1938u; }
        acc ^= 15093u;
        if ((n & 7u) == 3u) { acc ^= 678u; }
        acc ^= 18955u;
        acc ^= 1954u;
        if ((n & 7u) == 5u) { acc ^= 1133u; }
        acc += (n + 2343u) ^ seed_;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2250u; }
        if ((n & 7u) == 4u) { acc ^= 427u; }
        if ((n & 7u) == 6u) { acc ^= 1163u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2568u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1547u; }
        if ((n & 7u) == 6u) { acc ^= 331u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1549u; }
        if ((n & 7u) == 3u) { acc ^= 2800u; }
        acc ^= 5941u;
        acc += (n + 1899u) ^ seed_;
        acc += (n + 1574u) ^ seed_;
        acc ^= 40823u;
        acc += (n + 1493u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1177u; }
        acc += (n + 313u) ^ seed_;
        acc ^= 60200u;
        acc ^= 57019u;
        if ((n & 7u) == 1u) { acc ^= 1974u; }
        acc += (n + 151u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2805u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2363u; }
        if ((n & 7u) == 3u) { acc ^= 184u; }
        acc += (n + 1403u) ^ seed_;
        acc += (n + 1428u) ^ seed_;
        acc ^= 44822u;
        acc ^= 3055u;
        acc ^= 26706u;
        acc ^= 15551u;
        if ((n & 7u) == 3u) { acc ^= 1400u; }
        if ((n & 7u) == 3u) { acc ^= 1221u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 670u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 445u; }
        acc ^= 3431u;
        acc ^= 20632u;
        acc += (n + 2066u) ^ seed_;
        acc += (n + 1519u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2630u; }
        acc += (n + 45u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 198u; }
        acc += (n + 577u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1397u; }
        acc += (n + 2973u) ^ seed_;
        acc += (n + 1697u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2174u; }
        if ((n & 7u) == 3u) { acc ^= 275u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1894u; }
        if ((n & 7u) == 0u) { acc ^= 1776u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 319u; }
        acc ^= 56062u;
        if ((n & 7u) == 4u) { acc ^= 968u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2801u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2145u; }
        if ((n & 7u) == 5u) { acc ^= 2654u; }
        acc += (n + 2882u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 1085u; }
        acc += (n + 1178u) ^ seed_;
        acc += (n + 512u) ^ seed_;
        acc += (n + 2685u) ^ seed_;
        acc += (n + 1795u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 913u; }
        acc += (n + 1740u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 1289u; }
        if ((n & 7u) == 1u) { acc ^= 2284u; }
        if ((n & 7u) == 2u) { acc ^= 513u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 467u; }
        acc ^= 25930u;
        acc += (n + 2813u) ^ seed_;
        acc ^= 51481u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2181u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 401u; }
        if ((n & 7u) == 0u) { acc ^= 2314u; }
        acc += (n + 218u) ^ seed_;
        acc ^= 43256u;
        acc ^= 41674u;
        acc ^= 871u;
        if ((n & 7u) == 6u) { acc ^= 950u; }
        acc += (n + 2883u) ^ seed_;
        acc += (n + 963u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2031u; }
        acc += (n + 2565u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1017u; }
        if ((n & 7u) == 5u) { acc ^= 2801u; }
        if ((n & 7u) == 5u) { acc ^= 1175u; }
        acc ^= 36685u;
        acc ^= 26364u;
        acc ^= 31353u;
        if ((n & 7u) == 3u) { acc ^= 2802u; }
        acc ^= 43487u;
        if ((n & 7u) == 2u) { acc ^= 1665u; }
        if ((n & 7u) == 6u) { acc ^= 1819u; }
        acc += (n + 1354u) ^ seed_;
        acc ^= 10431u;
        acc += (n + 447u) ^ seed_;
        acc += (n + 158u) ^ seed_;
        acc += (n + 121u) ^ seed_;
        acc ^= 15768u;
        acc ^= 8053u;
        if ((n & 7u) == 4u) { acc ^= 2814u; }
        acc ^= 42127u;
        if ((n & 7u) == 5u) { acc ^= 876u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1296u; }
        acc += (n + 609u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 5u; }
        if ((n & 7u) == 3u) { acc ^= 1765u; }
        acc ^= 37323u;
        if ((n & 7u) == 1u) { acc ^= 844u; }
        if ((n & 7u) == 2u) { acc ^= 2080u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2272u; }
        acc += (n + 484u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 715u; }
        acc ^= 22758u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 894u; }
        if ((n & 7u) == 4u) { acc ^= 461u; }
        acc ^= 15u;
        if ((n & 7u) == 2u) { acc ^= 277u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2171u; }
        acc += (n + 1624u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 2550u; }
        acc ^= 35520u;
        acc += (n + 1775u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 574u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 536u; }
        if ((n & 7u) == 4u) { acc ^= 1864u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1538u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 924u; }
        if ((n & 7u) == 4u) { acc ^= 1407u; }
        acc ^= 47020u;
        acc += (n + 221u) ^ seed_;
        acc += (n + 382u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 2526u; }
        acc ^= 35959u;
        if ((n & 7u) == 0u) { acc ^= 448u; }
        acc ^= 40490u;
        acc ^= 39905u;
        acc ^= 24248u;
        acc += (n + 2785u) ^ seed_;
        acc += (n + 2053u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 2354u; }
        acc ^= 31995u;
        acc += (n + 1561u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 150u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1217u; }
        acc += (n + 1786u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 904u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 162u; }
        acc ^= 19663u;
        acc ^= 44641u;
        acc += (n + 377u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2190u; }
        acc += (n + 1735u) ^ seed_;
        acc += (n + 1648u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1591u; }
        acc += (n + 546u) ^ seed_;
        acc += (n + 2005u) ^ seed_;
        acc += (n + 1940u) ^ seed_;
        acc ^= 54351u;
        acc ^= 1741u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 254u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1330u; }
        if ((n & 7u) == 0u) { acc ^= 1910u; }
        if ((n & 7u) == 3u) { acc ^= 2179u; }
        if ((n & 7u) == 1u) { acc ^= 1122u; }
        if ((n & 7u) == 5u) { acc ^= 1724u; }
        acc += (n + 429u) ^ seed_;
        acc ^= 55291u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2064u; }
        acc += (n + 395u) ^ seed_;
        acc ^= 39550u;
        acc ^= 18559u;
        acc += (n + 1052u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2578u; }
        if ((n & 7u) == 6u) { acc ^= 1101u; }
        acc += (n + 2620u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 2248u; }
        acc ^= 23928u;
        if ((n & 7u) == 3u) { acc ^= 413u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 988u; }
        if ((n & 7u) == 3u) { acc ^= 1273u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2881u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2714u; }
        if ((n & 7u) == 0u) { acc ^= 899u; }
        acc ^= 36403u;
        acc += (n + 182u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 2475u; }
        if ((n & 7u) == 4u) { acc ^= 151u; }
        acc += (n + 2817u) ^ seed_;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 348u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1489u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2090u; }
        acc ^= 42414u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2682u; }
        acc ^= 28559u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 580u; }
        if ((n & 7u) == 1u) { acc ^= 1629u; }
        if ((n & 7u) == 6u) { acc ^= 889u; }
        acc += (n + 422u) ^ seed_;
        return acc;
    }
 private:
    unsigned seed_;
};
class local_diff_hunk_168e_0009 {
 public:
    explicit local_diff_hunk_168e_0009(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 794u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 273u; }
        acc += (n + 494u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2260u; }
        acc ^= 20549u;
        if ((n & 7u) == 3u) { acc ^= 1537u; }
        if ((n & 7u) == 3u) { acc ^= 1052u; }
        acc += (n + 2827u) ^ seed_;
        acc ^= 27598u;
        acc += (n + 1186u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 1819u; }
        if ((n & 7u) == 2u) { acc ^= 2161u; }
        acc += (n + 91u) ^ seed_;
        acc += (n + 596u) ^ seed_;
        acc ^= 10642u;
        acc += (n + 2904u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 358u; }
        acc ^= 11414u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1356u; }
        acc += (n + 2710u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 536u; }
        acc += (n + 1006u) ^ seed_;
        acc ^= 35816u;
        acc += (n + 2236u) ^ seed_;
        acc ^= 63105u;
        if ((n & 7u) == 4u) { acc ^= 1393u; }
        if ((n & 7u) == 4u) { acc ^= 2446u; }
        acc += (n + 84u) ^ seed_;
        acc += (n + 1739u) ^ seed_;
        acc ^= 48806u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2998u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 118u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2684u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2775u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 999u; }
        acc += (n + 1849u) ^ seed_;
        acc += (n + 2623u) ^ seed_;
        acc += (n + 1013u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2867u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2853u; }
        acc ^= 20202u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1104u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2563u; }
        acc ^= 20113u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2810u; }
        acc += (n + 1035u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1296u; }
        acc += (n + 1127u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 1867u; }
        acc += (n + 2120u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1764u; }
        acc += (n + 2354u) ^ seed_;
        acc ^= 40905u;
        if ((n & 7u) == 3u) { acc ^= 1654u; }
        acc ^= 38712u;
        acc ^= 20897u;
        if ((n & 7u) == 5u) { acc ^= 893u; }
        acc += (n + 1316u) ^ seed_;
        acc ^= 46725u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 139u; }
        acc ^= 48361u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1559u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2071u; }
        acc += (n + 1269u) ^ seed_;
        acc ^= 58487u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1680u; }
        if ((n & 7u) == 5u) { acc ^= 2301u; }
        acc += (n + 466u) ^ seed_;
        acc ^= 45567u;
        acc ^= 27370u;
        acc += (n + 2551u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2493u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1020u; }
        acc += (n + 296u) ^ seed_;
        acc ^= 40895u;
        acc ^= 26250u;
        acc ^= 48200u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2651u; }
        if ((n & 7u) == 0u) { acc ^= 675u; }
        acc += (n + 2014u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 487u; }
        acc += (n + 1781u) ^ seed_;
        acc += (n + 618u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 2262u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2278u; }
        acc += (n + 1992u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 107u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1338u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2726u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 77u; }
        acc ^= 661u;
        acc ^= 1287u;
        acc ^= 61478u;
        if ((n & 7u) == 2u) { acc ^= 1729u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2022u; }
        acc += (n + 1784u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 407u; }
        if ((n & 7u) == 1u) { acc ^= 2199u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2967u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2754u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1435u; }
        acc ^= 15731u;
        acc ^= 41980u;
        if ((n & 7u) == 0u) { acc ^= 2371u; }
        acc += (n + 1899u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 636u; }
        acc += (n + 111u) ^ seed_;
        acc += (n + 2538u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 256u; }
        if ((n & 7u) == 1u) { acc ^= 941u; }
        acc ^= 2158u;
        acc += (n + 2339u) ^ seed_;
        acc += (n + 2999u) ^ seed_;
        acc += (n + 2511u) ^ seed_;
        acc += (n + 632u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 183u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2986u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 859u; }
        acc ^= 46723u;
        if ((n & 7u) == 6u) { acc ^= 426u; }
        acc ^= 24988u;
        acc ^= 56760u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 679u; }
        if ((n & 7u) == 4u) { acc ^= 1636u; }
        if ((n & 7u) == 3u) { acc ^= 2709u; }
        acc ^= 21907u;
        acc += (n + 2600u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2657u; }
        acc += (n + 774u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2872u; }
        acc += (n + 2047u) ^ seed_;
        acc ^= 22090u;
        acc ^= 14600u;
        acc ^= 43320u;
        if ((n & 7u) == 4u) { acc ^= 2120u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 712u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 134u; }
        if ((n & 7u) == 6u) { acc ^= 2969u; }
        acc ^= 55238u;
        if ((n & 7u) == 4u) { acc ^= 822u; }
        acc += (n + 2369u) ^ seed_;
        acc ^= 9367u;
        if ((n & 7u) == 5u) { acc ^= 1381u; }
        if ((n & 7u) == 1u) { acc ^= 1714u; }
        acc ^= 9095u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1691u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1308u; }
        acc += (n + 289u) ^ seed_;
        acc += (n + 1407u) ^ seed_;
        acc += (n + 1198u) ^ seed_;
        acc ^= 48577u;
        if ((n & 7u) == 5u) { acc ^= 983u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 920u; }
        return acc;
    }
 private:
    unsigned seed_;
};
template <int K211>
unsigned local_diff_hunk_168e_000a(unsigned n) {
    unsigned acc = static_cast<unsigned>(K211) + 42u;
    acc ^= 53655u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3328u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 341u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3498u; }
    acc ^= 35891u;
    acc ^= 28168u;
    /* step 58ac */ acc = (acc << 1) ^ 2208u;
    acc += (n + 3383u) ^ 146u;
    acc += (n + 1290u) ^ 121u;
    acc ^= 32115u;
    acc += (n + 3138u) ^ 22u;
    acc += (n + 380u) ^ 172u;
    /* step 2e5b */ acc = (acc << 1) ^ 3526u;
    /* step bba0 */ acc = (acc << 1) ^ 912u;
    acc += (n + 1390u) ^ 232u;
    /* step 7f16 */ acc = (acc << 1) ^ 330u;
    if ((n & 8u) == 8u) { acc += 2195u; } else { acc ^= 41u; }
    if ((n & 1u) == 0u) { acc += 759u; } else { acc ^= 197u; }
    acc += (n + 786u) ^ 36u;
    /* step 8d35 */ acc = (acc << 1) ^ 2231u;
    /* step ce9a */ acc = (acc << 1) ^ 577u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3524u; }
    acc ^= 43152u;
    acc ^= 56308u;
    acc ^= 30375u;
    acc ^= 34487u;
    if ((n & 8u) == 0u) { acc += 2348u; } else { acc ^= 127u; }
    if ((n & 1u) == 0u) { acc += 800u; } else { acc ^= 242u; }
    /* step d8aa */ acc = (acc << 1) ^ 2506u;
    acc += (n + 2786u) ^ 163u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 209u; }
    acc ^= 24745u;
    acc += (n + 1750u) ^ 204u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 628u; }
    acc += (n + 761u) ^ 167u;
    acc ^= 7111u;
    acc ^= 32161u;
    /* step 04c3 */ acc = (acc << 1) ^ 382u;
    /* step 7422 */ acc = (acc << 1) ^ 551u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1422u; }
    acc += (n + 1488u) ^ 247u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 44u; }
    if ((n & 8u) == 0u) { acc += 3516u; } else { acc ^= 28u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3865u; }
    acc += (n + 1512u) ^ 116u;
    acc ^= 56650u;
    if ((n & 8u) == 8u) { acc += 2307u; } else { acc ^= 103u; }
    acc ^= 22639u;
    if ((n & 8u) == 0u) { acc += 3414u; } else { acc ^= 66u; }
    if ((n & 8u) == 0u) { acc += 179u; } else { acc ^= 155u; }
    acc += (n + 3837u) ^ 182u;
    acc += (n + 1844u) ^ 242u;
    if ((n & 1u) == 1u) { acc += 1497u; } else { acc ^= 138u; }
    acc ^= 35839u;
    acc ^= 3846u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2214u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 933u; }
    acc += (n + 3035u) ^ 210u;
    acc ^= 48443u;
    /* step ab1b */ acc = (acc << 1) ^ 3927u;
    /* step 2834 */ acc = (acc << 1) ^ 1849u;
    acc ^= 14359u;
    acc ^= 26518u;
    acc += (n + 1265u) ^ 143u;
    if ((n & 4u) == 4u) { acc += 1336u; } else { acc ^= 239u; }
    acc ^= 10694u;
    acc ^= 10175u;
    /* step a9a6 */ acc = (acc << 1) ^ 648u;
    if ((n & 4u) == 0u) { acc += 106u; } else { acc ^= 76u; }
    if ((n & 4u) == 0u) { acc += 668u; } else { acc ^= 47u; }
    acc ^= 20068u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2801u; }
    acc += (n + 221u) ^ 182u;
    acc ^= 5878u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3045u; }
    acc += (n + 462u) ^ 204u;
    acc += (n + 1407u) ^ 247u;
    /* step 04cb */ acc = (acc << 1) ^ 511u;
    if ((n & 2u) == 2u) { acc += 618u; } else { acc ^= 251u; }
    if ((n & 1u) == 0u) { acc += 379u; } else { acc ^= 195u; }
    acc += (n + 3088u) ^ 171u;
    acc += (n + 1747u) ^ 180u;
    if ((n & 8u) == 8u) { acc += 2670u; } else { acc ^= 139u; }
    /* step f2ef */ acc = (acc << 1) ^ 1400u;
    /* step 147f */ acc = (acc << 1) ^ 406u;
    acc ^= 53111u;
    /* step c080 */ acc = (acc << 1) ^ 1426u;
    if ((n & 1u) == 1u) { acc += 1388u; } else { acc ^= 206u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2664u; }
    /* step fc91 */ acc = (acc << 1) ^ 2067u;
    acc += (n + 1679u) ^ 224u;
    acc += (n + 410u) ^ 7u;
    /* step d7f1 */ acc = (acc << 1) ^ 3551u;
    acc ^= 7727u;
    acc += (n + 2081u) ^ 253u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1835u; }
    if ((n & 8u) == 8u) { acc += 3580u; } else { acc ^= 103u; }
    if ((n & 2u) == 2u) { acc += 3519u; } else { acc ^= 4u; }
    /* step a808 */ acc = (acc << 1) ^ 404u;
    acc ^= 39160u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 2963u; }
    acc += (n + 308u) ^ 152u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1635u; }
    acc ^= 27956u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 118u; }
    if ((n & 8u) == 8u) { acc += 3071u; } else { acc ^= 213u; }
    if ((n & 1u) == 0u) { acc += 51u; } else { acc ^= 83u; }
    acc += (n + 968u) ^ 6u;
    if ((n & 4u) == 0u) { acc += 2133u; } else { acc ^= 198u; }
    if ((n & 8u) == 8u) { acc += 2126u; } else { acc ^= 111u; }
    if ((n & 8u) == 0u) { acc += 3719u; } else { acc ^= 224u; }
    /* step 1c6a */ acc = (acc << 1) ^ 1496u;
    /* step 5d09 */ acc = (acc << 1) ^ 2770u;
    if ((n & 8u) == 8u) { acc += 3841u; } else { acc ^= 234u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1717u; }
    acc += (n + 2444u) ^ 153u;
    acc ^= 21484u;
    acc += (n + 1941u) ^ 2u;
    acc ^= 25911u;
    acc ^= 58162u;
    /* step 52da */ acc = (acc << 1) ^ 3179u;
    acc += (n + 2160u) ^ 107u;
    /* step ab62 */ acc = (acc << 1) ^ 1467u;
    acc += (n + 1521u) ^ 59u;
    if ((n & 2u) == 2u) { acc += 1161u; } else { acc ^= 167u; }
    /* step a496 */ acc = (acc << 1) ^ 3454u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1025u; }
    /* step aa9f */ acc = (acc << 1) ^ 598u;
    acc += (n + 261u) ^ 233u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 628u; }
    /* step 3b33 */ acc = (acc << 1) ^ 776u;
    acc += (n + 397u) ^ 56u;
    acc += (n + 3582u) ^ 168u;
    if ((n & 2u) == 0u) { acc += 62u; } else { acc ^= 169u; }
    /* step 944b */ acc = (acc << 1) ^ 413u;
    acc ^= 45843u;
    if ((n & 1u) == 0u) { acc += 3321u; } else { acc ^= 23u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 3050u; }
    /* step eeec */ acc = (acc << 1) ^ 2086u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1192u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1211u; }
    /* step 84ef */ acc = (acc << 1) ^ 3866u;
    acc += (n + 3373u) ^ 9u;
    acc ^= 38624u;
    if ((n & 2u) == 0u) { acc += 979u; } else { acc ^= 12u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1786u; }
    acc += (n + 789u) ^ 142u;
    if ((n & 4u) == 0u) { acc += 78u; } else { acc ^= 142u; }
    if ((n & 8u) == 8u) { acc += 3639u; } else { acc ^= 102u; }
    acc += (n + 3759u) ^ 161u;
    acc ^= 42372u;
    acc += (n + 318u) ^ 28u;
    if ((n & 1u) == 0u) { acc += 3740u; } else { acc ^= 226u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2658u; }
    acc ^= 20693u;
    /* step 1cec */ acc = (acc << 1) ^ 1952u;
    /* step e580 */ acc = (acc << 1) ^ 2339u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 786u; }
    acc ^= 21401u;
    acc += (n + 1928u) ^ 222u;
    /* step 32a6 */ acc = (acc << 1) ^ 2645u;
    acc ^= 1663u;
    /* step 8636 */ acc = (acc << 1) ^ 777u;
    /* step ca24 */ acc = (acc << 1) ^ 1008u;
    acc ^= 36642u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2881u; }
    acc += (n + 1625u) ^ 23u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1045u; }
    /* step adce */ acc = (acc << 1) ^ 2318u;
    /* step 8269 */ acc = (acc << 1) ^ 35u;
    acc ^= 50892u;
    acc ^= 65323u;
    if ((n & 2u) == 0u) { acc += 40u; } else { acc ^= 128u; }
    if ((n & 8u) == 0u) { acc += 1354u; } else { acc ^= 97u; }
    acc += (n + 1738u) ^ 25u;
    acc += (n + 364u) ^ 57u;
    acc ^= 12730u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1669u; }
    if ((n & 1u) == 0u) { acc += 3380u; } else { acc ^= 46u; }
    if ((n & 2u) == 0u) { acc += 446u; } else { acc ^= 207u; }
    if ((n & 2u) == 0u) { acc += 786u; } else { acc ^= 6u; }
    acc ^= 47392u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2115u; }
    /* step 09d9 */ acc = (acc << 1) ^ 3304u;
    acc ^= 26050u;
    /* step 01ff */ acc = (acc << 1) ^ 2677u;
    acc += (n + 2980u) ^ 129u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1535u; }
    acc ^= 29016u;
    acc += (n + 2503u) ^ 98u;
    /* step d21b */ acc = (acc << 1) ^ 1022u;
    if ((n & 4u) == 4u) { acc += 3007u; } else { acc ^= 236u; }
    acc ^= 26487u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3768u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1173u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 880u; }
    acc += (n + 3117u) ^ 193u;
    if ((n & 4u) == 4u) { acc += 3197u; } else { acc ^= 60u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1392u; }
    /* step 6078 */ acc = (acc << 1) ^ 1177u;
    acc ^= 20527u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3604u; }
    acc += (n + 3951u) ^ 85u;
    acc ^= 33479u;
    /* step 4e3a */ acc = (acc << 1) ^ 1368u;
    /* step 037c */ acc = (acc << 1) ^ 254u;
    /* step 5a72 */ acc = (acc << 1) ^ 2945u;
    acc ^= 30838u;
    acc += (n + 39u) ^ 118u;
    acc += (n + 1799u) ^ 222u;
    acc ^= 59870u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 3722u; }
    /* step cf28 */ acc = (acc << 1) ^ 3654u;
    acc += (n + 1149u) ^ 224u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 459u; }
    acc += (n + 201u) ^ 193u;
    /* step cf84 */ acc = (acc << 1) ^ 1013u;
    /* step 5f3b */ acc = (acc << 1) ^ 3894u;
    if ((n & 8u) == 8u) { acc += 26u; } else { acc ^= 152u; }
    /* step 71ec */ acc = (acc << 1) ^ 2199u;
    acc ^= 30840u;
    /* step c135 */ acc = (acc << 1) ^ 232u;
    acc += (n + 1675u) ^ 139u;
    /* step c78c */ acc = (acc << 1) ^ 2329u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 749u; }
    if ((n & 2u) == 0u) { acc += 2258u; } else { acc ^= 194u; }
    if ((n & 4u) == 4u) { acc += 2661u; } else { acc ^= 107u; }
    /* step fc4c */ acc = (acc << 1) ^ 99u;
    /* step a06d */ acc = (acc << 1) ^ 2867u;
    acc ^= 316u;
    if ((n & 8u) == 8u) { acc += 227u; } else { acc ^= 225u; }
    if ((n & 4u) == 4u) { acc += 2710u; } else { acc ^= 189u; }
    acc += (n + 3458u) ^ 156u;
    acc += (n + 3920u) ^ 170u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1276u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3413u; }
    acc ^= 40941u;
    /* step 5ea6 */ acc = (acc << 1) ^ 2053u;
    return acc;
}
template <int K238>
unsigned local_diff_hunk_168e_000b(unsigned n) {
    unsigned acc = static_cast<unsigned>(K238) + 94u;
    if ((n & 1u) == 1u) { acc += 1752u; } else { acc ^= 135u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 645u; }
    if ((n & 4u) == 0u) { acc += 2776u; } else { acc ^= 57u; }
    if ((n & 8u) == 0u) { acc += 2503u; } else { acc ^= 112u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2718u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2509u; }
    acc += (n + 54u) ^ 115u;
    acc ^= 17293u;
    acc += (n + 601u) ^ 24u;
    if ((n & 4u) == 4u) { acc += 195u; } else { acc ^= 53u; }
    if ((n & 8u) == 0u) { acc += 825u; } else { acc ^= 45u; }
    acc += (n + 1871u) ^ 227u;
    /* step 68e8 */ acc = (acc << 1) ^ 3984u;
    /* step 69a6 */ acc = (acc << 1) ^ 3493u;
    acc += (n + 3253u) ^ 144u;
    acc ^= 29496u;
    acc ^= 54585u;
    acc += (n + 1481u) ^ 196u;
    acc ^= 371u;
    /* step 88a4 */ acc = (acc << 1) ^ 1743u;
    acc += (n + 2322u) ^ 60u;
    if ((n & 2u) == 0u) { acc += 3647u; } else { acc ^= 73u; }
    /* step 6df1 */ acc = (acc << 1) ^ 901u;
    acc += (n + 1092u) ^ 108u;
    acc += (n + 513u) ^ 36u;
    acc += (n + 609u) ^ 68u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2160u; }
    if ((n & 4u) == 4u) { acc += 2673u; } else { acc ^= 21u; }
    /* step 15b5 */ acc = (acc << 1) ^ 1182u;
    if ((n & 8u) == 0u) { acc += 2839u; } else { acc ^= 148u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3154u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 437u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3063u; }
    /* step 3ddc */ acc = (acc << 1) ^ 3715u;
    if ((n & 1u) == 1u) { acc += 2915u; } else { acc ^= 125u; }
    /* step 4a13 */ acc = (acc << 1) ^ 3523u;
    /* step 7138 */ acc = (acc << 1) ^ 1511u;
    acc += (n + 1722u) ^ 243u;
    acc += (n + 2799u) ^ 173u;
    if ((n & 8u) == 0u) { acc += 2147u; } else { acc ^= 167u; }
    acc += (n + 2900u) ^ 31u;
    acc += (n + 1408u) ^ 7u;
    acc += (n + 2456u) ^ 62u;
    if ((n & 8u) == 0u) { acc += 3492u; } else { acc ^= 135u; }
    acc ^= 62617u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 3179u; }
    acc ^= 65470u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 1399u; }
    acc ^= 28880u;
    /* step 0bce */ acc = (acc << 1) ^ 3051u;
    acc ^= 8119u;
    acc += (n + 3662u) ^ 192u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3515u; }
    acc ^= 32614u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 889u; }
    /* step c6d8 */ acc = (acc << 1) ^ 860u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 2831u; }
    acc += (n + 3245u) ^ 212u;
    acc += (n + 1622u) ^ 4u;
    acc ^= 23037u;
    acc ^= 28771u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 924u; }
    acc += (n + 2515u) ^ 166u;
    acc ^= 34572u;
    /* step e2ab */ acc = (acc << 1) ^ 1833u;
    acc ^= 58419u;
    /* step 16f6 */ acc = (acc << 1) ^ 1318u;
    acc ^= 38328u;
    if ((n & 1u) == 0u) { acc += 3576u; } else { acc ^= 68u; }
    acc += (n + 649u) ^ 143u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 126u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 2143u; }
    if ((n & 8u) == 8u) { acc += 400u; } else { acc ^= 224u; }
    if ((n & 2u) == 2u) { acc += 956u; } else { acc ^= 185u; }
    acc += (n + 2380u) ^ 135u;
    /* step 0d87 */ acc = (acc << 1) ^ 638u;
    if ((n & 2u) == 0u) { acc += 393u; } else { acc ^= 206u; }
    /* step 38bb */ acc = (acc << 1) ^ 3473u;
    acc ^= 3988u;
    acc += (n + 74u) ^ 240u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 918u; }
    acc ^= 45091u;
    /* step 07f3 */ acc = (acc << 1) ^ 1630u;
    acc ^= 19804u;
    /* step 7d76 */ acc = (acc << 1) ^ 553u;
    acc += (n + 3707u) ^ 250u;
    acc += (n + 3120u) ^ 125u;
    if ((n & 2u) == 0u) { acc += 776u; } else { acc ^= 165u; }
    if ((n & 1u) == 0u) { acc += 3288u; } else { acc ^= 150u; }
    /* step 0f3e */ acc = (acc << 1) ^ 996u;
    if ((n & 4u) == 4u) { acc += 1250u; } else { acc ^= 185u; }
    acc += (n + 1503u) ^ 126u;
    acc ^= 16772u;
    if ((n & 4u) == 4u) { acc += 1021u; } else { acc ^= 92u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 3997u; }
    acc ^= 2780u;
    /* step 2836 */ acc = (acc << 1) ^ 185u;
    acc ^= 42575u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1176u; }
    /* step dafd */ acc = (acc << 1) ^ 1680u;
    /* step 8201 */ acc = (acc << 1) ^ 2330u;
    acc ^= 33484u;
    acc ^= 37808u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 3965u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2520u; }
    /* step c1a2 */ acc = (acc << 1) ^ 1630u;
    if ((n & 2u) == 0u) { acc += 2009u; } else { acc ^= 3u; }
    /* step 5f60 */ acc = (acc << 1) ^ 3506u;
    acc ^= 65047u;
    acc += (n + 1023u) ^ 114u;
    if ((n & 4u) == 4u) { acc += 962u; } else { acc ^= 26u; }
    if ((n & 4u) == 0u) { acc += 3425u; } else { acc ^= 179u; }
    acc += (n + 1396u) ^ 13u;
    acc += (n + 917u) ^ 113u;
    acc ^= 35563u;
    acc ^= 45652u;
    /* step 8a24 */ acc = (acc << 1) ^ 1500u;
    /* step 1887 */ acc = (acc << 1) ^ 1012u;
    acc ^= 26910u;
    /* step ad2d */ acc = (acc << 1) ^ 3708u;
    acc ^= 17773u;
    acc += (n + 1949u) ^ 250u;
    if ((n & 8u) == 8u) { acc += 2512u; } else { acc ^= 3u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3324u; }
    /* step 755a */ acc = (acc << 1) ^ 1590u;
    if ((n & 1u) == 0u) { acc += 1376u; } else { acc ^= 109u; }
    if ((n & 8u) == 0u) { acc += 1997u; } else { acc ^= 200u; }
    /* step bd9f */ acc = (acc << 1) ^ 200u;
    acc += (n + 435u) ^ 108u;
    /* step 6bfb */ acc = (acc << 1) ^ 1347u;
    if ((n & 4u) == 0u) { acc += 18u; } else { acc ^= 246u; }
    acc ^= 38910u;
    acc ^= 53377u;
    acc += (n + 3368u) ^ 87u;
    acc += (n + 458u) ^ 37u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3987u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 1151u; }
    /* step b741 */ acc = (acc << 1) ^ 2627u;
    /* step 0ab4 */ acc = (acc << 1) ^ 694u;
    if ((n & 8u) == 8u) { acc += 2468u; } else { acc ^= 179u; }
    acc ^= 45719u;
    acc ^= 22837u;
    /* step c097 */ acc = (acc << 1) ^ 1286u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1924u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 3780u; }
    acc += (n + 3138u) ^ 40u;
    acc += (n + 1118u) ^ 161u;
    /* step 47fa */ acc = (acc << 1) ^ 1215u;
    acc ^= 24713u;
    /* step 14fd */ acc = (acc << 1) ^ 2101u;
    if ((n & 8u) == 0u) { acc += 558u; } else { acc ^= 36u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1101u; }
    acc ^= 54777u;
    /* step cdd1 */ acc = (acc << 1) ^ 3088u;
    if ((n & 2u) == 2u) { acc += 271u; } else { acc ^= 5u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 304u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 751u; }
    /* step 2a01 */ acc = (acc << 1) ^ 3772u;
    if ((n & 8u) == 8u) { acc += 1121u; } else { acc ^= 223u; }
    acc += (n + 2497u) ^ 156u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3672u; }
    if ((n & 4u) == 4u) { acc += 608u; } else { acc ^= 23u; }
    if ((n & 8u) == 8u) { acc += 1577u; } else { acc ^= 86u; }
    if ((n & 4u) == 4u) { acc += 200u; } else { acc ^= 244u; }
    acc ^= 14795u;
    acc += (n + 1803u) ^ 237u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 121u; }
    acc += (n + 2816u) ^ 115u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1669u; }
    if ((n & 8u) == 0u) { acc += 379u; } else { acc ^= 222u; }
    if ((n & 1u) == 0u) { acc += 3023u; } else { acc ^= 21u; }
    if ((n & 4u) == 4u) { acc += 2982u; } else { acc ^= 251u; }
    if ((n & 1u) == 1u) { acc += 2030u; } else { acc ^= 57u; }
    if ((n & 1u) == 0u) { acc += 2956u; } else { acc ^= 116u; }
    acc += (n + 3501u) ^ 73u;
    acc ^= 36953u;
    acc += (n + 3316u) ^ 198u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3989u; }
    acc += (n + 636u) ^ 16u;
    acc ^= 42685u;
    acc += (n + 3600u) ^ 55u;
    acc ^= 29361u;
    acc ^= 42108u;
    acc += (n + 2397u) ^ 34u;
    acc += (n + 3639u) ^ 152u;
    if ((n & 1u) == 1u) { acc += 498u; } else { acc ^= 235u; }
    if ((n & 4u) == 4u) { acc += 613u; } else { acc ^= 86u; }
    return acc;
}
class local_diff_hunk_168e_000c {
 public:
    explicit local_diff_hunk_168e_000c(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 584u;
        if ((n & 7u) == 3u) { acc ^= 211u; }
        acc += (n + 44u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2492u; }
        acc ^= 59438u;
        acc += (n + 1492u) ^ seed_;
        acc += (n + 649u) ^ seed_;
        acc ^= 4346u;
        if ((n & 7u) == 4u) { acc ^= 2356u; }
        if ((n & 7u) == 1u) { acc ^= 986u; }
        acc += (n + 150u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 1861u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1460u; }
        acc += (n + 133u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 558u; }
        acc ^= 55033u;
        acc += (n + 1378u) ^ seed_;
        acc += (n + 1825u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 55u; }
        acc ^= 11657u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 334u; }
        acc += (n + 2165u) ^ seed_;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1845u; }
        acc += (n + 1036u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 1206u; }
        return acc;
    }
 private:
    unsigned seed_;
};
class local_diff_hunk_168e_000d {
 public:
    explicit local_diff_hunk_168e_000d(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 90u;
        if ((n & 7u) == 6u) { acc ^= 151u; }
        acc ^= 25827u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 373u; }
        if ((n & 7u) == 3u) { acc ^= 2882u; }
        if ((n & 7u) == 6u) { acc ^= 1185u; }
        acc += (n + 419u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 741u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1890u; }
        acc ^= 14578u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1836u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 40u; }
        if ((n & 7u) == 2u) { acc ^= 2030u; }
        acc ^= 20920u;
        acc ^= 31054u;
        acc += (n + 546u) ^ seed_;
        acc ^= 44042u;
        if ((n & 7u) == 4u) { acc ^= 1176u; }
        acc += (n + 165u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 680u; }
        acc ^= 31602u;
        acc += (n + 1285u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 481u; }
        acc += (n + 2158u) ^ seed_;
        acc += (n + 446u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1118u; }
        acc ^= 39489u;
        if ((n & 7u) == 3u) { acc ^= 781u; }
        if ((n & 7u) == 6u) { acc ^= 1604u; }
        acc += (n + 1590u) ^ seed_;
        acc ^= 58697u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1480u; }
        acc ^= 53522u;
        acc ^= 3369u;
        acc += (n + 566u) ^ seed_;
        acc ^= 47783u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1147u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2613u; }
        if ((n & 7u) == 3u) { acc ^= 1958u; }
        acc ^= 22402u;
        if ((n & 7u) == 0u) { acc ^= 2214u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 434u; }
        if ((n & 7u) == 1u) { acc ^= 929u; }
        if ((n & 7u) == 2u) { acc ^= 1354u; }
        acc ^= 57591u;
        if ((n & 7u) == 5u) { acc ^= 1375u; }
        acc ^= 32514u;
        acc += (n + 1339u) ^ seed_;
        acc ^= 63706u;
        if ((n & 7u) == 4u) { acc ^= 951u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 965u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 996u; }
        acc += (n + 1172u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 1260u; }
        acc ^= 46683u;
        if ((n & 7u) == 6u) { acc ^= 280u; }
        acc ^= 5492u;
        if ((n & 7u) == 1u) { acc ^= 1375u; }
        acc += (n + 1235u) ^ seed_;
        acc ^= 30431u;
        acc ^= 45668u;
        acc ^= 63990u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2351u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 848u; }
        if ((n & 7u) == 4u) { acc ^= 1009u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1134u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 518u; }
        if ((n & 7u) == 0u) { acc ^= 2086u; }
        acc += (n + 417u) ^ seed_;
        acc += (n + 403u) ^ seed_;
        acc += (n + 2334u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 888u; }
        if ((n & 7u) == 2u) { acc ^= 819u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1531u; }
        if ((n & 7u) == 0u) { acc ^= 1871u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 183u; }
        if ((n & 7u) == 6u) { acc ^= 2150u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 832u; }
        acc += (n + 1147u) ^ seed_;
        acc += (n + 1275u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2483u; }
        acc ^= 45849u;
        acc += (n + 1883u) ^ seed_;
        acc ^= 40703u;
        acc ^= 34348u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 409u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 984u; }
        acc += (n + 1000u) ^ seed_;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 371u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2255u; }
        acc ^= 65202u;
        acc += (n + 2347u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 511u; }
        if ((n & 7u) == 1u) { acc ^= 729u; }
        if ((n & 7u) == 4u) { acc ^= 593u; }
        acc += (n + 2434u) ^ seed_;
        acc ^= 30561u;
        if ((n & 7u) == 2u) { acc ^= 1835u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2654u; }
        if ((n & 7u) == 6u) { acc ^= 1854u; }
        acc += (n + 2499u) ^ seed_;
        acc += (n + 1846u) ^ seed_;
        acc ^= 8484u;
        acc += (n + 46u) ^ seed_;
        acc += (n + 2570u) ^ seed_;
        acc ^= 63068u;
        acc ^= 2147u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 498u; }
        acc += (n + 1453u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 2329u; }
        if ((n & 7u) == 2u) { acc ^= 741u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2102u; }
        acc ^= 21190u;
        if ((n & 7u) == 2u) { acc ^= 74u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2351u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1221u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 552u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 657u; }
        if ((n & 7u) == 4u) { acc ^= 2525u; }
        if ((n & 7u) == 4u) { acc ^= 1565u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1219u; }
        acc += (n + 2591u) ^ seed_;
        acc += (n + 554u) ^ seed_;
        acc += (n + 108u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2219u; }
        acc ^= 13654u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2860u; }
        acc ^= 56028u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 941u; }
        acc ^= 45862u;
        if ((n & 7u) == 4u) { acc ^= 1742u; }
        acc += (n + 224u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 1485u; }
        acc += (n + 367u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1675u; }
        acc ^= 1795u;
        acc += (n + 1915u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1232u; }
        acc += (n + 1459u) ^ seed_;
        acc += (n + 555u) ^ seed_;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 676u; }
        acc ^= 24946u;
        if ((n & 7u) == 6u) { acc ^= 2083u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 794u; }
        if ((n & 7u) == 4u) { acc ^= 2435u; }
        acc ^= 5849u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2333u; }
        acc ^= 48083u;
        acc += (n + 2278u) ^ seed_;
        acc += (n + 984u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 2772u; }
        if ((n & 7u) == 6u) { acc ^= 1819u; }
        if ((n & 7u) == 3u) { acc ^= 844u; }
        acc += (n + 1436u) ^ seed_;
        acc ^= 20378u;
        acc += (n + 1390u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1597u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1524u; }
        acc ^= 1613u;
        acc ^= 25767u;
        acc ^= 64890u;
        acc += (n + 2602u) ^ seed_;
        acc += (n + 2221u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2024u; }
        acc += (n + 2838u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 1525u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2937u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2097u; }
        if ((n & 7u) == 6u) { acc ^= 798u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 2052u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 379u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1528u; }
        acc ^= 47985u;
        if ((n & 7u) == 4u) { acc ^= 2489u; }
        if ((n & 7u) == 1u) { acc ^= 2758u; }
        acc += (n + 2094u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 1587u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1933u; }
        acc ^= 51392u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 448u; }
        if ((n & 7u) == 1u) { acc ^= 1034u; }
        acc ^= 31659u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 15u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2850u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1205u; }
        acc ^= 29443u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2123u; }
        acc += (n + 380u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 35u; }
        acc ^= 32371u;
        acc ^= 4252u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1188u; }
        acc ^= 40484u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2495u; }
        acc ^= 42990u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2732u; }
        acc += (n + 846u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 160u; }
        acc += (n + 1661u) ^ seed_;
        acc ^= 13056u;
        if ((n & 7u) == 3u) { acc ^= 1307u; }
        acc += (n + 1918u) ^ seed_;
        acc += (n + 2940u) ^ seed_;
        acc += (n + 2706u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 1698u; }
        acc ^= 63324u;
        if ((n & 7u) == 0u) { acc ^= 690u; }
        acc ^= 2581u;
        if ((n & 7u) == 3u) { acc ^= 419u; }
        if ((n & 7u) == 4u) { acc ^= 1595u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 27u; }
        if ((n & 7u) == 5u) { acc ^= 2376u; }
        if ((n & 7u) == 4u) { acc ^= 664u; }
        acc += (n + 2861u) ^ seed_;
        acc ^= 20032u;
        if ((n & 7u) == 3u) { acc ^= 2234u; }
        if ((n & 7u) == 2u) { acc ^= 2355u; }
        acc += (n + 2880u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 1497u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1622u; }
        acc += (n + 426u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1653u; }
        acc ^= 406u;
        acc ^= 64223u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2366u; }
        acc += (n + 1667u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 2383u; }
        if ((n & 7u) == 3u) { acc ^= 2797u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 702u; }
        if ((n & 7u) == 3u) { acc ^= 1701u; }
        if ((n & 7u) == 3u) { acc ^= 1305u; }
        acc += (n + 120u) ^ seed_;
        acc += (n + 2991u) ^ seed_;
        acc ^= 47450u;
        acc ^= 22064u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2926u; }
        acc ^= 63206u;
        return acc;
    }
 private:
    unsigned seed_;
};
template <int K220>
unsigned local_diff_hunk_168e_000e(unsigned n) {
    unsigned acc = static_cast<unsigned>(K220) + 19u;
    if ((n & 8u) == 8u) { acc += 2011u; } else { acc ^= 52u; }
    if ((n & 8u) == 8u) { acc += 3583u; } else { acc ^= 69u; }
    acc ^= 17527u;
    acc += (n + 3237u) ^ 172u;
    if ((n & 2u) == 2u) { acc += 1261u; } else { acc ^= 8u; }
    acc ^= 10872u;
    acc += (n + 209u) ^ 127u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3412u; }
    acc += (n + 3632u) ^ 248u;
    acc += (n + 552u) ^ 46u;
    if ((n & 1u) == 0u) { acc += 510u; } else { acc ^= 79u; }
    acc += (n + 1979u) ^ 247u;
    acc ^= 51761u;
    if ((n & 8u) == 8u) { acc += 3045u; } else { acc ^= 221u; }
    acc ^= 3177u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 142u; }
    acc += (n + 980u) ^ 14u;
    acc += (n + 1205u) ^ 159u;
    if ((n & 4u) == 0u) { acc += 3595u; } else { acc ^= 61u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2486u; }
    if ((n & 1u) == 0u) { acc += 1518u; } else { acc ^= 113u; }
    if ((n & 4u) == 4u) { acc += 2009u; } else { acc ^= 12u; }
    acc ^= 46506u;
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 2442u; }
    acc += (n + 948u) ^ 110u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2615u; }
    acc ^= 11172u;
    if ((n & 8u) == 8u) { acc += 3221u; } else { acc ^= 60u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2194u; }
    if ((n & 1u) == 0u) { acc += 498u; } else { acc ^= 248u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2024u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 2570u; }
    acc += (n + 2724u) ^ 225u;
    if ((n & 1u) == 1u) { acc += 3947u; } else { acc ^= 134u; }
    if ((n & 1u) == 0u) { acc += 3642u; } else { acc ^= 246u; }
    acc += (n + 1065u) ^ 191u;
    if ((n & 1u) == 1u) { acc += 3116u; } else { acc ^= 143u; }
    acc ^= 11959u;
    if ((n & 8u) == 0u) { acc += 3878u; } else { acc ^= 58u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 3801u; }
    if ((n & 8u) == 0u) { acc += 3410u; } else { acc ^= 66u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 920u; }
    if ((n & 1u) == 0u) { acc += 149u; } else { acc ^= 137u; }
    if ((n & 4u) == 4u) { acc += 1051u; } else { acc ^= 64u; }
    acc ^= 52098u;
    /* step 97c9 */ acc = (acc << 1) ^ 3853u;
    acc += (n + 309u) ^ 228u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1796u; }
    /* step 3f0a */ acc = (acc << 1) ^ 2230u;
    acc ^= 3459u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 442u; }
    if ((n & 1u) == 1u) { acc += 1293u; } else { acc ^= 230u; }
    if ((n & 2u) == 0u) { acc += 2699u; } else { acc ^= 253u; }
    acc += (n + 1019u) ^ 113u;
    if ((n & 8u) == 8u) { acc += 2811u; } else { acc ^= 172u; }
    if ((n & 4u) == 0u) { acc += 2793u; } else { acc ^= 5u; }
    acc ^= 33912u;
    acc ^= 13535u;
    acc += (n + 1974u) ^ 47u;
    acc ^= 65220u;
    /* step 93e0 */ acc = (acc << 1) ^ 1481u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 1537u; }
    acc += (n + 2410u) ^ 15u;
    acc ^= 34249u;
    /* step c03c */ acc = (acc << 1) ^ 3675u;
    acc ^= 19876u;
    /* step 6a23 */ acc = (acc << 1) ^ 3134u;
    /* step 8bf2 */ acc = (acc << 1) ^ 646u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 354u; }
    acc += (n + 954u) ^ 101u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 201u; }
    acc += (n + 2149u) ^ 36u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3567u; }
    if ((n & 8u) == 0u) { acc += 3953u; } else { acc ^= 177u; }
    if ((n & 8u) == 0u) { acc += 2413u; } else { acc ^= 182u; }
    if ((n & 1u) == 1u) { acc += 362u; } else { acc ^= 166u; }
    /* step a3c7 */ acc = (acc << 1) ^ 1885u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 31u; }
    acc += (n + 3731u) ^ 242u;
    /* step 4a3f */ acc = (acc << 1) ^ 1053u;
    acc += (n + 2304u) ^ 150u;
    /* step 9509 */ acc = (acc << 1) ^ 3560u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 2377u; }
    if ((n & 4u) == 4u) { acc += 3793u; } else { acc ^= 80u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 448u; }
    if ((n & 8u) == 0u) { acc += 3137u; } else { acc ^= 161u; }
    acc ^= 27321u;
    if ((n & 8u) == 0u) { acc += 2403u; } else { acc ^= 98u; }
    if ((n & 2u) == 0u) { acc += 526u; } else { acc ^= 34u; }
    acc ^= 18918u;
    if ((n & 1u) == 0u) { acc += 2813u; } else { acc ^= 23u; }
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3040u; }
    acc += (n + 512u) ^ 112u;
    /* step 594c */ acc = (acc << 1) ^ 2432u;
    if ((n & 1u) == 0u) { acc += 3105u; } else { acc ^= 47u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 2036u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3778u; }
    /* step bf2d */ acc = (acc << 1) ^ 2700u;
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 82u; }
    /* step 88bf */ acc = (acc << 1) ^ 2389u;
    if ((n & 4u) == 0u) { acc += 2299u; } else { acc ^= 9u; }
    /* step 52e2 */ acc = (acc << 1) ^ 2793u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1952u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2657u; }
    /* step c16a */ acc = (acc << 1) ^ 3431u;
    acc += (n + 3424u) ^ 8u;
    if ((n & 1u) == 1u) { acc += 1173u; } else { acc ^= 101u; }
    acc += (n + 1763u) ^ 176u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3721u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1612u; }
    acc ^= 9008u;
    /* step 9b54 */ acc = (acc << 1) ^ 277u;
    /* step f04b */ acc = (acc << 1) ^ 1601u;
    acc ^= 11473u;
    if ((n & 2u) == 2u) { acc += 3317u; } else { acc ^= 41u; }
    if ((n & 2u) == 2u) { acc += 2254u; } else { acc ^= 101u; }
    acc += (n + 840u) ^ 81u;
    /* step ef55 */ acc = (acc << 1) ^ 2574u;
    acc ^= 39160u;
    /* step d07d */ acc = (acc << 1) ^ 2706u;
    if ((n & 1u) == 0u) { acc += 1066u; } else { acc ^= 156u; }
    acc += (n + 1253u) ^ 5u;
    if ((n & 2u) == 2u) { acc += 3647u; } else { acc ^= 131u; }
    acc ^= 27407u;
    acc += (n + 3056u) ^ 80u;
    acc += (n + 2221u) ^ 228u;
    acc ^= 41290u;
    if ((n & 2u) == 0u) { acc += 3280u; } else { acc ^= 78u; }
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 2716u; }
    acc += (n + 984u) ^ 239u;
    if ((n & 2u) == 2u) { acc += 183u; } else { acc ^= 126u; }
    if ((n & 8u) == 8u) { acc += 3723u; } else { acc ^= 238u; }
    acc += (n + 1849u) ^ 124u;
    if ((n & 1u) == 0u) { acc += 2027u; } else { acc ^= 13u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3833u; }
    acc += (n + 1686u) ^ 110u;
    acc ^= 11386u;
    /* step 1e95 */ acc = (acc << 1) ^ 378u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 934u; }
    acc += (n + 3166u) ^ 35u;
    /* step 6689 */ acc = (acc << 1) ^ 3272u;
    acc ^= 802u;
    if ((n & 1u) == 0u) { acc += 3208u; } else { acc ^= 164u; }
    /* step bf6d */ acc = (acc << 1) ^ 2713u;
    if ((n & 4u) == 4u) { acc += 826u; } else { acc ^= 42u; }
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 2805u; }
    acc ^= 18241u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2726u; }
    acc ^= 42497u;
    acc ^= 40539u;
    /* step c2a7 */ acc = (acc << 1) ^ 1099u;
    acc += (n + 2614u) ^ 1u;
    for (unsigned int i = 0; i < 8u; ++i) { acc ^= i + 481u; }
    if ((n & 2u) == 2u) { acc += 3330u; } else { acc ^= 176u; }
    acc += (n + 3563u) ^ 29u;
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1965u; }
    /* step 2606 */ acc = (acc << 1) ^ 3109u;
    acc ^= 56530u;
    acc ^= 12243u;
    acc ^= 14940u;
    acc += (n + 2564u) ^ 70u;
    acc += (n + 2585u) ^ 7u;
    /* step f39d */ acc = (acc << 1) ^ 1084u;
    acc ^= 25447u;
    acc += (n + 2805u) ^ 42u;
    if ((n & 4u) == 0u) { acc += 2827u; } else { acc ^= 75u; }
    acc += (n + 3227u) ^ 186u;
    acc ^= 45197u;
    if ((n & 4u) == 0u) { acc += 1919u; } else { acc ^= 213u; }
    if ((n & 8u) == 0u) { acc += 2841u; } else { acc ^= 61u; }
    /* step a8d7 */ acc = (acc << 1) ^ 811u;
    acc += (n + 3800u) ^ 242u;
    acc ^= 51692u;
    if ((n & 4u) == 0u) { acc += 197u; } else { acc ^= 135u; }
    acc += (n + 1611u) ^ 23u;
    /* step 1438 */ acc = (acc << 1) ^ 547u;
    acc += (n + 1613u) ^ 53u;
    acc += (n + 3273u) ^ 239u;
    if ((n & 8u) == 8u) { acc += 2651u; } else { acc ^= 70u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 2347u; }
    acc ^= 34075u;
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 3946u; }
    acc ^= 8821u;
    if ((n & 1u) == 1u) { acc += 3977u; } else { acc ^= 117u; }
    acc += (n + 2453u) ^ 12u;
    /* step 06b0 */ acc = (acc << 1) ^ 2695u;
    acc += (n + 574u) ^ 221u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 1676u; }
    if ((n & 1u) == 1u) { acc += 712u; } else { acc ^= 22u; }
    if ((n & 2u) == 0u) { acc += 1039u; } else { acc ^= 34u; }
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 232u; }
    if ((n & 8u) == 0u) { acc += 1530u; } else { acc ^= 75u; }
    /* step b50c */ acc = (acc << 1) ^ 3463u;
    /* step c6d2 */ acc = (acc << 1) ^ 1947u;
    /* step 6138 */ acc = (acc << 1) ^ 3466u;
    acc += (n + 3005u) ^ 202u;
    /* step 0e3e */ acc = (acc << 1) ^ 3492u;
    acc ^= 61801u;
    acc ^= 58756u;
    /* step 18dc */ acc = (acc << 1) ^ 3421u;
    acc += (n + 1334u) ^ 17u;
    acc ^= 34529u;
    acc += (n + 2941u) ^ 86u;
    /* step 7e16 */ acc = (acc << 1) ^ 1592u;
    for (unsigned int i = 0; i < 6u; ++i) { acc ^= i + 3628u; }
    acc += (n + 1781u) ^ 138u;
    acc += (n + 2733u) ^ 33u;
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 2897u; }
    acc ^= 54653u;
    acc ^= 55087u;
    acc ^= 49769u;
    acc += (n + 1983u) ^ 201u;
    acc += (n + 2970u) ^ 211u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 1960u; }
    return acc;
}
class local_diff_hunk_168e_000f {
 public:
    explicit local_diff_hunk_168e_000f(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 209u;
        acc += (n + 173u) ^ seed_;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 465u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1151u; }
        acc += (n + 359u) ^ seed_;
        acc += (n + 2307u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1713u; }
        if ((n & 7u) == 5u) { acc ^= 2543u; }
        acc += (n + 1294u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 265u; }
        if ((n & 7u) == 2u) { acc ^= 1695u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 1908u; }
        if ((n & 7u) == 2u) { acc ^= 1859u; }
        acc += (n + 1000u) ^ seed_;
        acc += (n + 2654u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1858u; }
        if ((n & 7u) == 0u) { acc ^= 1002u; }
        acc ^= 35078u;
        if ((n & 7u) == 1u) { acc ^= 2752u; }
        acc ^= 7723u;
        if ((n & 7u) == 4u) { acc ^= 1581u; }
        acc ^= 43793u;
        acc += (n + 629u) ^ seed_;
        acc += (n + 2158u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 468u; }
        acc += (n + 1769u) ^ seed_;
        acc ^= 55641u;
        if ((n & 7u) == 0u) { acc ^= 1345u; }
        acc ^= 13811u;
        acc += (n + 307u) ^ seed_;
        acc += (n + 1916u) ^ seed_;
        acc += (n + 2209u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 671u; }
        if ((n & 7u) == 0u) { acc ^= 2884u; }
        acc += (n + 1575u) ^ seed_;
        acc ^= 59006u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 560u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 697u; }
        acc ^= 36001u;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 792u; }
        if ((n & 7u) == 3u) { acc ^= 2734u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2646u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 350u; }
        acc ^= 8006u;
        acc += (n + 361u) ^ seed_;
        acc ^= 50080u;
        acc ^= 46953u;
        if ((n & 7u) == 1u) { acc ^= 2500u; }
        acc ^= 10377u;
        acc ^= 42567u;
        if ((n & 7u) == 2u) { acc ^= 1639u; }
        if ((n & 7u) == 6u) { acc ^= 948u; }
        acc ^= 52984u;
        if ((n & 7u) == 0u) { acc ^= 2757u; }
        if ((n & 7u) == 3u) { acc ^= 1642u; }
        acc += (n + 2730u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 1574u; }
        acc ^= 43424u;
        acc += (n + 1937u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 109u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1119u; }
        acc ^= 56988u;
        acc ^= 13819u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2485u; }
        acc ^= 47594u;
        if ((n & 7u) == 6u) { acc ^= 97u; }
        if ((n & 7u) == 2u) { acc ^= 307u; }
        acc ^= 2052u;
        acc += (n + 2098u) ^ seed_;
        acc ^= 10042u;
        acc ^= 29366u;
        acc ^= 12155u;
        if ((n & 7u) == 2u) { acc ^= 2075u; }
        acc ^= 64072u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1466u; }
        if ((n & 7u) == 4u) { acc ^= 2171u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2621u; }
        acc += (n + 2288u) ^ seed_;
        acc ^= 34575u;
        acc ^= 40226u;
        acc ^= 14999u;
        acc ^= 39587u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1183u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 274u; }
        acc ^= 46633u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 2106u; }
        acc += (n + 2071u) ^ seed_;
        acc += (n + 1797u) ^ seed_;
        acc ^= 38047u;
        if ((n & 7u) == 3u) { acc ^= 797u; }
        acc ^= 46149u;
        if ((n & 7u) == 4u) { acc ^= 2846u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 166u; }
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2846u; }
        if ((n & 7u) == 0u) { acc ^= 641u; }
        acc += (n + 1087u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1598u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 1527u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1714u; }
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 150u; }
        acc ^= 62180u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1518u; }
        acc += (n + 2418u) ^ seed_;
        acc += (n + 86u) ^ seed_;
        acc ^= 8413u;
        acc ^= 12969u;
        acc += (n + 1321u) ^ seed_;
        acc += (n + 2354u) ^ seed_;
        acc += (n + 440u) ^ seed_;
        acc += (n + 2753u) ^ seed_;
        acc += (n + 1014u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 356u; }
        if ((n & 7u) == 3u) { acc ^= 2952u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 330u; }
        acc ^= 46397u;
        acc ^= 55461u;
        if ((n & 7u) == 0u) { acc ^= 769u; }
        acc ^= 46082u;
        acc += (n + 1916u) ^ seed_;
        acc += (n + 759u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 2723u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 46u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2621u; }
        acc ^= 14715u;
        acc ^= 62833u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1077u; }
        acc += (n + 1340u) ^ seed_;
        acc += (n + 1112u) ^ seed_;
        acc += (n + 177u) ^ seed_;
        acc += (n + 2912u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 2611u; }
        if ((n & 7u) == 6u) { acc ^= 215u; }
        acc ^= 58438u;
        if ((n & 7u) == 0u) { acc ^= 2693u; }
        acc += (n + 2974u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1439u; }
        if ((n & 7u) == 0u) { acc ^= 2733u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 2750u; }
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 248u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1240u; }
        acc ^= 14714u;
        if ((n & 7u) == 4u) { acc ^= 127u; }
        if ((n & 7u) == 0u) { acc ^= 1089u; }
        acc ^= 44218u;
        if ((n & 7u) == 1u) { acc ^= 2491u; }
        acc ^= 34852u;
        return acc;
    }
 private:
    unsigned seed_;
};
class local_diff_hunk_168e_0010 {
 public:
    explicit local_diff_hunk_168e_0010(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 155u;
        acc += (n + 2925u) ^ seed_;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 761u; }
        acc += (n + 2911u) ^ seed_;
        acc ^= 62772u;
        acc += (n + 2939u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 2145u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 1984u; }
        acc ^= 18659u;
        acc += (n + 2731u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 2743u; }
        acc += (n + 1074u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 39u; }
        acc ^= 60052u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 2353u; }
        if ((n & 7u) == 4u) { acc ^= 963u; }
        acc ^= 31658u;
        if ((n & 7u) == 0u) { acc ^= 798u; }
        acc ^= 37373u;
        if ((n & 7u) == 4u) { acc ^= 2288u; }
        acc += (n + 2391u) ^ seed_;
        acc ^= 51476u;
        for (unsigned i = 0; i < 7u; ++i) { acc += i + 194u; }
        acc += (n + 1583u) ^ seed_;
        acc ^= 21096u;
        for (unsigned i = 0; i < 5u; ++i) { acc += i + 510u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1172u; }
        if ((n & 7u) == 3u) { acc ^= 1808u; }
        if ((n & 7u) == 0u) { acc ^= 2548u; }
        acc ^= 32035u;
        if ((n & 7u) == 5u) { acc ^= 636u; }
        acc += (n + 1433u) ^ seed_;
        acc += (n + 1902u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 49u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 757u; }
        if ((n & 7u) == 0u) { acc ^= 2081u; }
        acc += (n + 2188u) ^ seed_;
        acc += (n + 1473u) ^ seed_;
        acc ^= 23051u;
        acc += (n + 2830u) ^ seed_;
        acc ^= 22817u;
        acc += (n + 2852u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 239u; }
        if ((n & 7u) == 4u) { acc ^= 1277u; }
        if ((n & 7u) == 0u) { acc ^= 1659u; }
        if ((n & 7u) == 1u) { acc ^= 2632u; }
        acc ^= 5127u;
        acc ^= 35832u;
        acc ^= 47509u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1410u; }
        acc += (n + 481u) ^ seed_;
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 224u; }
        if ((n & 7u) == 4u) { acc ^= 2597u; }
        acc ^= 40083u;
        if ((n & 7u) == 2u) { acc ^= 1006u; }
        if ((n & 7u) == 4u) { acc ^= 18u; }
        acc += (n + 2807u) ^ seed_;
        acc ^= 8109u;
        acc += (n + 2631u) ^ seed_;
        acc ^= 28870u;
        acc += (n + 2156u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 593u; }
        acc += (n + 1347u) ^ seed_;
        acc += (n + 1735u) ^ seed_;
        acc += (n + 2666u) ^ seed_;
        acc += (n + 724u) ^ seed_;
        if ((n & 7u) == 2u) { acc ^= 1273u; }
        acc ^= 32239u;
        acc += (n + 217u) ^ seed_;
        acc ^= 19290u;
        acc ^= 9345u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 2465u; }
        if ((n & 7u) == 2u) { acc ^= 2295u; }
        acc += (n + 2538u) ^ seed_;
        acc += (n + 678u) ^ seed_;
        acc ^= 30071u;
        acc += (n + 2311u) ^ seed_;
        acc ^= 38367u;
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 1392u; }
        acc += (n + 368u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 681u; }
        acc ^= 39497u;
        acc ^= 50446u;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 945u; }
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1009u; }
        acc += (n + 678u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 913u; }
        acc ^= 23503u;
        acc += (n + 2787u) ^ seed_;
        acc += (n + 2472u) ^ seed_;
        acc ^= 245u;
        if ((n & 7u) == 1u) { acc ^= 1267u; }
        acc ^= 7628u;
        for (unsigned i = 0; i < 3u; ++i) { acc += i + 1358u; }
        acc += (n + 2371u) ^ seed_;
        if ((n & 7u) == 6u) { acc ^= 152u; }
        acc ^= 48833u;
        if ((n & 7u) == 2u) { acc ^= 1304u; }
        acc += (n + 894u) ^ seed_;
        if ((n & 7u) == 3u) { acc ^= 1478u; }
        if ((n & 7u) == 6u) { acc ^= 1727u; }
        for (unsigned i = 0; i < 9u; ++i) { acc += i + 2037u; }
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 1865u; }
        acc += (n + 2647u) ^ seed_;
        acc ^= 64995u;
        acc += (n + 2028u) ^ seed_;
        acc += (n + 1602u) ^ seed_;
        if ((n & 7u) == 4u) { acc ^= 1575u; }
        for (unsigned i = 0; i < 8u; ++i) { acc += i + 2940u; }
        return acc;
    }
 private:
    unsigned seed_;
};
static unsigned local_diff_hunk_168e_0011(unsigned n) {
    unsigned acc = 50050u;
    /* step 9b58 */ acc = (acc << 1) ^ 1518u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 499u; }
    acc += (n + 1474u) ^ 3u;
    acc += (n + 1446u) ^ 192u;
    acc += (n + 2359u) ^ 135u;
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 2319u; }
    if ((n & 8u) == 0u) { acc += 2603u; } else { acc ^= 14u; }
    for (unsigned int i = 0; i < 4u; ++i) { acc ^= i + 134u; }
    for (unsigned int i = 0; i < 2u; ++i) { acc ^= i + 1697u; }
    acc += (n + 3910u) ^ 176u;
    if ((n & 8u) == 0u) { acc += 1965u; } else { acc ^= 215u; }
    acc += (n + 1404u) ^ 183u;
    if ((n & 2u) == 0u) { acc += 2412u; } else { acc ^= 229u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 2273u; }
    acc ^= 34523u;
    /* step f3d2 */ acc = (acc << 1) ^ 2834u;
    acc += (n + 2174u) ^ 216u;
    if ((n & 8u) == 0u) { acc += 2859u; } else { acc ^= 210u; }
    if ((n & 8u) == 0u) { acc += 337u; } else { acc ^= 233u; }
    /* step b081 */ acc = (acc << 1) ^ 3416u;
    for (unsigned int i = 0; i < 11u; ++i) { acc ^= i + 3130u; }
    acc += (n + 2042u) ^ 65u;
    /* step 55bc */ acc = (acc << 1) ^ 1227u;
    /* step 6172 */ acc = (acc << 1) ^ 566u;
    /* step 4c03 */ acc = (acc << 1) ^ 1138u;
    acc += (n + 657u) ^ 90u;
    acc ^= 15948u;
    acc += (n + 1745u) ^ 243u;
    /* step 8faa */ acc = (acc << 1) ^ 1680u;
    acc ^= 60311u;
    if ((n & 8u) == 0u) { acc += 851u; } else { acc ^= 174u; }
    acc += (n + 3786u) ^ 247u;
    acc += (n + 3492u) ^ 83u;
    if ((n & 4u) == 4u) { acc += 3416u; } else { acc ^= 11u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 51u; }
    for (unsigned int i = 0; i < 3u; ++i) { acc ^= i + 1997u; }
    /* step 1fcc */ acc = (acc << 1) ^ 2054u;
    acc += (n + 2884u) ^ 125u;
    /* step 2b5d */ acc = (acc << 1) ^ 1677u;
    return acc;
}
template <int K111>
unsigned local_diff_hunk_168e_0012(unsigned n) {
    unsigned acc = static_cast<unsigned>(K111) + 36u;
    acc += (n + 2851u) ^ 134u;
    if ((n & 4u) == 4u) { acc += 2133u; } else { acc ^= 34u; }
    for (unsigned int i = 0; i < 10u; ++i) { acc ^= i + 3299u; }
    for (unsigned int i = 0; i < 5u; ++i) { acc ^= i + 1587u; }
    if ((n & 2u) == 0u) { acc += 1462u; } else { acc ^= 39u; }
    if ((n & 1u) == 0u) { acc += 1126u; } else { acc ^= 237u; }
    /* step a048 */ acc = (acc << 1) ^ 2147u;
    acc ^= 38895u;
    if ((n & 2u) == 2u) { acc += 3545u; } else { acc ^= 166u; }
    /* step 85df */ acc = (acc << 1) ^ 2353u;
    for (unsigned int i = 0; i < 9u; ++i) { acc ^= i + 191u; }
    for (unsigned int i = 0; i < 7u; ++i) { acc ^= i + 928u; }
    if ((n & 4u) == 0u) { acc += 3332u; } else { acc ^= 189u; }
    acc ^= 2254u;
    acc += (n + 1366u) ^ 246u;
    acc ^= 64710u;
    /* step 94ce */ acc = (acc << 1) ^ 2971u;
    acc ^= 45724u;
    /* step 6e39 */ acc = (acc << 1) ^ 1167u;
    /* step ba63 */ acc = (acc << 1) ^ 3648u;
    if ((n & 1u) == 0u) { acc += 1756u; } else { acc ^= 184u; }
    /* step bf0d */ acc = (acc << 1) ^ 2908u;
    if ((n & 1u) == 1u) { acc += 3651u; } else { acc ^= 98u; }
    acc ^= 17974u;
    if ((n & 1u) == 0u) { acc += 2317u; } else { acc ^= 192u; }
    acc += (n + 390u) ^ 174u;
    if ((n & 8u) == 8u) { acc += 2437u; } else { acc ^= 76u; }
    if ((n & 4u) == 4u) { acc += 3479u; } else { acc ^= 19u; }
    acc += (n + 3654u) ^ 250u;
    acc += (n + 2799u) ^ 217u;
    acc += (n + 1707u) ^ 153u;
    /* step 92f1 */ acc = (acc << 1) ^ 414u;
    return acc;
}
class local_diff_hunk_168e_0013 {
 public:
    explicit local_diff_hunk_168e_0013(unsigned seed) : seed_(seed) {}
    unsigned fold(unsigned n) const {
        unsigned acc = seed_ ^ 695u;
        for (unsigned i = 0; i < 6u; ++i) { acc += i + 1536u; }
        acc ^= 1686u;
        acc += (n + 605u) ^ seed_;
        if ((n & 7u) == 0u) { acc ^= 507u; }
        if ((n & 7u) == 0u) { acc ^= 2245u; }
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1045u; }
        acc += (n + 1006u) ^ seed_;
        acc += (n + 2861u) ^ seed_;
        if ((n & 7u) == 1u) { acc ^= 429u; }
        acc ^= 47957u;
        acc ^= 53435u;
        acc += (n + 1176u) ^ seed_;
        for (unsigned i = 0; i < 4u; ++i) { acc += i + 170u; }
        acc += (n + 1888u) ^ seed_;
        acc ^= 46007u;
        for (unsigned i = 0; i < 2u; ++i) { acc += i + 1136u; }
        if ((n & 7u) == 6u) { acc ^= 175u; }
        acc ^= 30205u;
        if ((n & 7u) == 1u) { acc ^= 1499u; }
        acc += (n + 2276u) ^ seed_;
        if ((n & 7u) == 5u) { acc ^= 1584u; }
        acc ^= 44209u;
        return acc;
    }
 private:
    unsigned seed_;
};
/*..............................................*/
