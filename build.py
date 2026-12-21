
#!/usr/bin/env python3
import os, json, html, shutil
ROOT=os.path.dirname(os.path.abspath(__file__))
BRAND="Top Formal Wear"; DOMAIN="topformalwear.cv"; BASE=f"https://{DOMAIN}"
PINTEREST="https://www.pinterest.com/topformalwear/"; TAG="nidaparveen0b-20"; DATE="2026-12-21"
def uns(pid,w=1200): return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=80"
def amz_img(asin): return f"https://m.media-amazon.com/images/P/{asin}.01._SCLZZZZZZZ_.jpg"
def buy(asin): return f"https://www.amazon.com/dp/{asin}?tag={TAG}"
# Products: real Amazon ASINs from search, image verified >8KB (not placeholder) 2026-12-21
PRODUCTS=[
 ("Maggy London Long Sleeve Ruched Formal Evening Gown","B0DQ21H4HG","Ruched shoulder, V-back fitted bodice maxi gown for evening events."),
 ("Morgan & Co Satin Maxi Gown with Cowl Neck","B0DK5YB9DP","Draped cowl neck satin gown with lace-up back for prom and wedding guests."),
 ("Morgan & Co Elegant Satin Evening Gown","B0CZVFJR5H","Satin maxi gown styling for formal nights and celebrations."),
 ("Alex Evenings Long Rosette Mother of the Bride Dress","B07KQF7RCC","Short sleeve rosette formal gown, wedding guest ready."),
 ("Alex Evenings Stretch Lace Bodice Gown","B017QZ1UM8","3/4 sleeve lace bodice mother of the bride dress."),
 ("Alex Evenings Long Dress with Shawl","B0BQ5HWHNB","Sleeveless long gown with matching shawl for coverage."),
 ("Alex Evenings Matte Jersey Illusion Sleeve Gown","B099FNS3RH","Classic black matte jersey gown with illusion sleeves."),
 ("Alex Evenings Sequin Cold Shoulder Gown","B083CF7M6V","Stretch sequin dress with flutter sleeves."),
 ("Alex Evenings Cascade Ruffle Slit Gown","B0CQDGLB1Z","Sleeveless cascade ruffle dress with front slit."),
 ("Alex Evenings Sweetheart Illusion Neckline Gown","B08NYHVHG5","Illusion neckline gown with chiffon shawl."),
 ("Alex Evenings Rosette Formal Gown","B01N48WX2X","Rosette detail formal gown for weddings and galas."),
]

# Products per article: ONLY subject/color-matching Amazon products.
# Every ASIN image verified HTTP200 >8KB and visually checked 2026-12-21
# (black article = black dresses only, prom = prom gowns, etc.)
PRODUCTS_BY_SLUG={
"black-dress-outfits":[("YMDUCH Off Shoulder Bodycon Long Black Formal Dress","B09VRWM82D","Black floor-length off-shoulder bodycon gown."),("Princess Polly Romani Black Lace Maxi Dress","B0D1DK6LS8","Black lace maxi dress over nude lining."),("Xscape Long Off Shoulder Black Scuba Crepe Slit Dress","B0C924YB6W","Black off-shoulder floor gown with front slit."),("Xscape One Shoulder Black Ruched Evening Dress","B0DK649JVS","Black one-shoulder floor-length gown with side slit."),("Xscape Long Sleeve Black V-Neck Formal Gown","B0CCB4L5CY","Black long-sleeve gown with floral applique skirt."),("Calvin Klein Black Sheath Dress with Bell Sleeves","B07JW4HBXR","Black knee-length sheath with chiffon bell sleeves."),("Calvin Klein Black Ruffle Hem Faux Wrap Dress","B0CPPL77SS","Black ruffle-hem faux wrap dress."),("Xscape Black Evening Gown with Beaded Mesh Sleeves","B09RSWDL5N","Black floor gown with beaded mesh sleeves.")],
"formal-dresses-for-women":[("Miusol Black Floral Lace Formal Maxi Dress","B07JFM7H62","Black lace bodice with full chiffon floor skirt."),("Calvin Klein One Shoulder Ruched Gown","B07N1TMBTP","Champagne one-shoulder ruched floor gown."),("J Kara Scallop Beaded Pop Over Gown","B07V91BJB4","Purple beaded bodice formal gown."),("Betsy & Adam Cowl Neck Drape Back Gown","B0GJG89X66","Teal fitted formal floor gown."),("Betsy & Adam Satin Drop Shoulder Floor Dress","B0GCBTBV8R","Burgundy satin formal floor gown."),("Betsy & Adam Black Ruched Wrap Dress","B0CDDLJX9Q","Black sleeveless ruched wrap floor dress.")],
"evening-gowns":[("Adrianna Papell Beaded Long 3D Floral Dress","B0DGHXHCFD","Green floor-length evening gown with floral beading."),("Adrianna Papell Beaded Cape Long Dress","B0D9533QDK","Champagne beaded evening gown with cape sleeves."),("Adrianna Papell Beaded Halter Long Dress","B07986PHPP","Ivory halter-neck beaded evening gown."),("Alex Evenings Sequin Cold Shoulder Evening Gown","B07SJ5QS5W","Silver sequin floor-length evening gown."),("Alex Evenings Sequin Bodice Empire Waist Gown","B0CWYD5FN9","Purple empire-waist evening gown."),("Adrianna Papell Bead Chiffon Long Dress","B0GP9QKFM9","Navy evening gown with beaded cape overlay.")],
"cocktail-dresses":[("Xscape Short Scuba Crepe Ruffle Cocktail Dress","B0CC6Y1RWB","Navy short off-shoulder ruffle cocktail dress."),("Alex Evenings Short Embroidered Cocktail Dress","B099GMQPTB","Navy silver sequin knee-length cocktail dress."),("Adrianna Papell Rose Blush Beaded Short Dress","B0C42DNPT2","Rose blush beaded short cocktail dress."),("Alex Evenings Floral Embroidered Cocktail Sheath","B0CKV6YFGJ","Lilac sequin-embroidered cocktail sheath."),("Adrianna Papell Green Beaded Short Dress","B0DTBT6VZ6","Green sequin short cocktail dress."),("Adrianna Papell Blue Beaded Short Dress","B0DN8HB894","Blue sequin short cocktail dress.")],
"prom-dresses":[("Adrianna Papell All Over Sequin Prom Gown","B071NZRC8Y","Champagne gold sequin floor-length prom gown."),("R&M Richards Sequin Embellished Prom Gown","B086297F28","Lavender sequin prom gown with sash."),("R&M Richards Sequin Lace Mermaid Prom Gown","B0C3KR7ZF8","Dark plum sequin lace prom gown."),("Betsy & Adam Red One Shoulder Prom Gown","B0C6YPSBKK","Red one-shoulder floor-length prom gown."),("Betsy & Adam Navy Halter Tiered Ruffle Prom Gown","B0CDFDCPDC","Navy halter prom gown with tiered ruffle slit."),("Betsy & Adam Pink Glitter Prom Gown","B09MPB77J1","Pale pink glitter floor-length prom gown.")],
"wedding-guest-dresses":[("Adrianna Papell Sleeveless Tea Length Dress","B017UOGWUA","Navy satin tea-length wedding guest dress."),("Betsy & Adam Burgundy Satin Floor Dress","B0GCBTBV8R","Burgundy satin wedding guest gown."),("Betsy & Adam Teal Boat Neck Ruffle Gown","B09CX6JZJH","Dark teal ruffle wedding guest gown."),("Xscape Red One Shoulder Floor Dress","B0DK651XQR","Red one-shoulder wedding guest gown."),("Calvin Klein Aubergine Fit and Flare Midi Dress","B0F28WBH9B","Aubergine midi wedding guest dress."),("Adrianna Papell Bead Chiffon Cape Dress","B0GP9QKFM9","Black beaded cape chiffon wedding guest gown.")],
"mother-of-the-bride-dresses":[("Alex Evenings Cascade Ruffle Mother of the Bride Dress","B08NYGFSTM","Taupe lace mother of the bride gown with slit."),("Alex Evenings Lace Bodice Mother of the Bride Dress","B082F2Y6P7","Shell pink lace mother of the bride dress."),("Alex Evenings Sequin Bodice Mother of the Bride Gown","B083K997JH","Navy sequin bodice mother of the bride gown."),("Alex Evenings Mother of the Bride Dress with Shawl","B08NYHVHG5","Lavender lace mother of the bride gown with shawl."),("Alex Evenings Tea Length Mother of the Bride Gown","B0887ZFLM6","Blush tea-length mother of the bride dress."),("Alex Evenings Rosette Mother of the Bride Dress","B0797NQ8JD","Champagne rosette mother of the bride gown.")],
"bridesmaid-dresses":[("Adrianna Papell Beaded Long 3D Floral Bridesmaid Dress","B0C41VK54L","Champagne beaded long bridesmaid gown."),("Adrianna Papell Petal Sleeve Bead Long Dress","B0F15MV57F","Light blue beaded bridesmaid gown."),("Adrianna Papell Floral Beaded Godet Gown","B0CR1W5CR6","Blush pink floral beaded bridesmaid gown."),("Betsy & Adam Champagne Drape Sleeve Dress","B0CTLSRFR1","Blush metallic drape-sleeve bridesmaid gown."),("Betsy & Adam Bordeaux Wrap Knot Dress","B0C69WY3D1","Burgundy long-sleeve bridesmaid gown."),("Xscape Pine Ruffle Collar Ruched Dress","B0CGTBP2X9","Dark green off-shoulder bridesmaid gown.")],
"ball-gowns":[("Adrianna Papell Colorblock Mikado Ball Gown","B0GKCW6NT2","Voluminous black and ivory ball gown skirt."),("Xscape High Low Ballgown","B076DP7C1P","Navy floral full-skirt ballgown."),("Alex Evenings Jacquard Off Shoulder Ballgown","B0CC3VLFR5","Full-skirt jacquard ballgown with pockets."),("Alex Evenings Floral Ballgown with Pockets","B0G16NRSB4","Blue floral full A-line ballgown."),("Alex Evenings Satin Ballgown with Tie Belt","B083CFD9RZ","Navy satin full-skirt ballgown."),("Adrianna Papell Embellished Mikado Gown","B0FD5DLNNB","Navy mikado A-line ball gown.")],
"mermaid-dresses":[("Adrianna Papell Strapless Draped Jacquard Mermaid Gown","B0FXHJH646","Teal fitted mermaid gown flaring at hem."),("Adrianna Papell Wine Halter Mermaid Gown","B0FHJ5PHV4","Wine fitted mermaid evening gown."),("Adrianna Papell One Shoulder Jacquard Mermaid Gown","B0D952GGXN","Magenta navy one-shoulder mermaid gown."),("Adrianna Papell Metallic Mesh Draped Mermaid Gown","B0BN2Q39TF","Sage green fitted mermaid gown."),("Adrianna Papell Stardust Pleated Mermaid Gown","B0BGDR5XY2","Magenta pleated fitted mermaid gown."),("Adrianna Papell Beaded Mermaid Gown","B09PFD9F8R","Silver beaded fitted mermaid gown.")],
"flower-girl-dresses":[("Adrianna Papell Beaded Long 3D Floral Dress","B0C41VK54L","Champagne beaded long dress in a soft light tone to coordinate with a flower girl dress."),("Adrianna Papell Petal Sleeve Bead Long Dress","B0F15MV57F","Light blue beaded dress, a gentle colour that pairs with ivory flower girl dresses."),("Adrianna Papell Floral Beaded Godet Gown","B0CR1W5CR6","Blush pink floral beaded gown to echo a blush flower girl sash or petals."),("Betsy & Adam Champagne Drape Sleeve Dress","B0CTLSRFR1","Blush metallic drape-sleeve dress for attendants matching the flower girl palette."),("Alex Evenings Tea Length Dress","B0887ZFLM6","Blush tea-length dress in a soft shade that sits happily beside flower girl ivory."),("Alex Evenings Rosette Formal Dress","B0797NQ8JD","Champagne rosette dress, light and romantic next to a flower girl gown.")],
"pageant-dresses":[("Adrianna Papell All Over Sequin Gown","B071NZRC8Y","Champagne gold sequin floor-length pageant gown that catches stage light."),("R&M Richards Sequin Embellished Gown","B086297F28","Lavender sequin pageant gown with sash detail."),("R&M Richards Sequin Lace Mermaid Gown","B0C3KR7ZF8","Dark plum sequin lace pageant gown with a fitted silhouette."),("Betsy & Adam Red One Shoulder Gown","B0C6YPSBKK","Red one-shoulder floor-length pageant gown with strong stage presence."),("Betsy & Adam Navy Halter Tiered Ruffle Gown","B0CDFDCPDC","Navy halter pageant gown with tiered ruffle slit for movement."),("Betsy & Adam Pink Glitter Gown","B09MPB77J1","Pale pink glitter floor-length pageant gown.")],
"homecoming-dresses":[("Betsy & Adam Pink Glitter Dress","B09MPB77J1","Pale pink glitter homecoming dress with party sparkle."),("Betsy & Adam Red One Shoulder Dress","B0C6YPSBKK","Red one-shoulder homecoming gown for a bold entrance."),("Betsy & Adam Navy Halter Tiered Ruffle Dress","B0CDFDCPDC","Navy halter homecoming dress with tiered ruffle slit."),("Adrianna Papell All Over Sequin Dress","B071NZRC8Y","Champagne gold sequin homecoming gown."),("Xscape High Low Ballgown","B076DP7C1P","Navy floral full-skirt homecoming ballgown."),("Alex Evenings Floral Ballgown with Pockets","B0G16NRSB4","Blue floral A-line homecoming ballgown with pockets.")],
"quinceanera-dresses":[("Adrianna Papell Colorblock Mikado Ball Gown","B0GKCW6NT2","Voluminous black and ivory quinceanera ball gown skirt."),("Xscape High Low Ballgown","B076DP7C1P","Navy floral full-skirt quinceanera ballgown."),("Alex Evenings Jacquard Off Shoulder Ballgown","B0CC3VLFR5","Full-skirt jacquard quinceanera ballgown with pockets."),("Alex Evenings Floral Ballgown with Pockets","B0G16NRSB4","Blue floral full A-line quinceanera ballgown."),("Alex Evenings Satin Ballgown with Tie Belt","B083CFD9RZ","Navy satin full-skirt quinceanera ballgown."),("Adrianna Papell Embellished Mikado Gown","B0FD5DLNNB","Navy mikado A-line quinceanera ball gown.")],
"sweet-16-dresses":[("Betsy & Adam Pink Glitter Gown","B09MPB77J1","Pale pink glitter Sweet 16 gown made for birthday photos."),("R&M Richards Sequin Embellished Gown","B086297F28","Lavender sequin Sweet 16 gown with sash."),("Adrianna Papell All Over Sequin Gown","B071NZRC8Y","Champagne gold sequin Sweet 16 floor gown."),("Alex Evenings Floral Ballgown with Pockets","B0G16NRSB4","Blue floral full A-line Sweet 16 ballgown."),("Alex Evenings Jacquard Off Shoulder Ballgown","B0CC3VLFR5","Full-skirt jacquard Sweet 16 ballgown with pockets."),("Adrianna Papell Colorblock Mikado Ball Gown","B0GKCW6NT2","Voluminous black and ivory Sweet 16 ball gown.")],
"debutante-dresses":[("Adrianna Papell Colorblock Mikado Ball Gown","B0GKCW6NT2","Black and ivory voluminous debutante ball gown."),("Alex Evenings Satin Ballgown with Tie Belt","B083CFD9RZ","Navy satin full-skirt debutante ballgown."),("Adrianna Papell Embellished Mikado Gown","B0FD5DLNNB","Navy mikado A-line debutante gown."),("Adrianna Papell All Over Sequin Gown","B071NZRC8Y","Champagne gold sequin debutante floor gown."),("R&M Richards Sequin Embellished Gown","B086297F28","Lavender sequin debutante gown with sash."),("Alex Evenings Jacquard Off Shoulder Ballgown","B0CC3VLFR5","Off-shoulder jacquard debutante ballgown with pockets.")],
"a-line-dresses-for-women":[("Alex Evenings Floral A-Line Ballgown","B0G16NRSB4","Blue floral full A-line dress with pockets."),("Adrianna Papell Embellished Mikado A-Line Gown","B0FD5DLNNB","Navy mikado A-line formal dress."),("Miusol Black Floral Lace Formal Maxi Dress","B07JFM7H62","Black lace bodice with full A-line chiffon floor skirt."),("Calvin Klein One Shoulder Ruched Gown","B07N1TMBTP","Champagne one-shoulder ruched A-line floor gown."),("J Kara Scallop Beaded Pop Over Gown","B07V91BJB4","Purple beaded bodice A-line formal gown."),("Betsy & Adam Satin Drop Shoulder Floor Dress","B0GCBTBV8R","Burgundy satin A-line formal floor dress.")],
"sheath-dresses-for-women":[("Alex Evenings Floral Embroidered Cocktail Sheath","B0CKV6YFGJ","Lilac sequin-embroidered sheath dress."),("Calvin Klein Black Sheath Dress with Bell Sleeves","B07JW4HBXR","Black knee-length sheath dress with chiffon bell sleeves."),("Betsy & Adam Cowl Neck Drape Back Gown","B0GJG89X66","Teal fitted sheath-style formal floor gown."),("Betsy & Adam Black Ruched Wrap Dress","B0CDDLJX9Q","Black sleeveless ruched sheath-style floor dress."),("Xscape Short Scuba Crepe Ruffle Dress","B0CC6Y1RWB","Navy short off-shoulder fitted sheath-style cocktail dress."),("Adrianna Papell Blue Beaded Short Dress","B0DN8HB894","Blue sequin fitted sheath-style short dress.")],
"empire-waist-dresses":[("Alex Evenings Sequin Bodice Empire Waist Gown","B0CWYD5FN9","Purple empire waist evening gown with sequin bodice."),("Adrianna Papell Beaded Cape Long Dress","B0D9533QDK","Champagne beaded empire-style evening gown with cape sleeves."),("Adrianna Papell Beaded Halter Long Dress","B07986PHPP","Ivory halter-neck beaded empire-style evening gown."),("Miusol Black Floral Lace Formal Maxi Dress","B07JFM7H62","Black lace bodice empire-style maxi with chiffon skirt."),("Adrianna Papell Bead Chiffon Long Dress","B0GP9QKFM9","Navy empire-style gown with beaded cape overlay."),("Calvin Klein One Shoulder Ruched Gown","B07N1TMBTP","Champagne one-shoulder ruched empire-style floor gown.")],
"tea-length-dresses":[("Adrianna Papell Sleeveless Tea Length Dress","B017UOGWUA","Navy satin tea length dress."),("Alex Evenings Tea Length Dress","B0887ZFLM6","Blush tea length formal dress."),("Calvin Klein Aubergine Fit and Flare Midi Dress","B0F28WBH9B","Aubergine midi tea length style dress."),("Alex Evenings Short Embroidered Cocktail Dress","B099GMQPTB","Navy silver sequin knee-length tea length style dress."),("Adrianna Papell Rose Blush Beaded Short Dress","B0C42DNPT2","Rose blush beaded tea length style cocktail dress."),("Adrianna Papell Green Beaded Short Dress","B0DTBT6VZ6","Green sequin tea length style short dress.")],
"mini-dresses-for-women":[("Xscape Short Scuba Crepe Ruffle Mini Dress","B0CC6Y1RWB","Navy short off-shoulder ruffle mini dress."),("Alex Evenings Short Embroidered Mini Dress","B099GMQPTB","Navy silver sequin short mini dress."),("Adrianna Papell Rose Blush Beaded Mini Dress","B0C42DNPT2","Rose blush beaded short mini dress."),("Alex Evenings Floral Embroidered Mini Dress","B0CKV6YFGJ","Lilac sequin-embroidered short mini dress."),("Adrianna Papell Green Beaded Mini Dress","B0DTBT6VZ6","Green sequin short mini dress."),("Adrianna Papell Blue Beaded Mini Dress","B0DN8HB894","Blue sequin short mini dress.")],
"midi-dresses-for-women":[("Adrianna Papell Sleeveless Tea Length Midi Dress","B017UOGWUA","Navy satin midi dress below the knee."),("Alex Evenings Tea Length Midi Dress","B0887ZFLM6","Blush midi formal dress."),("Calvin Klein Aubergine Fit and Flare Midi Dress","B0F28WBH9B","Aubergine fit and flare midi dress."),("Alex Evenings Short Embroidered Midi Dress","B099GMQPTB","Navy silver sequin midi-style dress."),("Adrianna Papell Rose Blush Beaded Midi Dress","B0C42DNPT2","Rose blush beaded midi-style dress."),("Adrianna Papell Green Beaded Midi Dress","B0DTBT6VZ6","Green sequin midi-style dress.")],
"maxi-dresses-for-women":[("Miusol Black Floral Lace Formal Maxi Dress","B07JFM7H62","Black lace bodice with full chiffon floor-length maxi skirt."),("Calvin Klein One Shoulder Ruched Maxi Gown","B07N1TMBTP","Champagne one-shoulder ruched floor-length maxi gown."),("J Kara Scallop Beaded Pop Over Maxi Gown","B07V91BJB4","Purple beaded bodice formal maxi gown."),("Betsy & Adam Cowl Neck Drape Back Maxi Gown","B0GJG89X66","Teal fitted formal floor-length maxi gown."),("Betsy & Adam Satin Drop Shoulder Maxi Dress","B0GCBTBV8R","Burgundy satin formal floor-length maxi dress."),("Betsy & Adam Black Ruched Wrap Maxi Dress","B0CDDLJX9Q","Black sleeveless ruched wrap floor-length maxi dress.")],
"bodycon-dresses-for-women":[("YMDUCH Off Shoulder Bodycon Long Black Formal Dress","B09VRWM82D","Black floor-length off-shoulder bodycon gown."),("Adrianna Papell Strapless Draped Jacquard Bodycon Gown","B0FXHJH646","Teal fitted bodycon-style gown flaring at the hem."),("Adrianna Papell Wine Halter Bodycon Gown","B0FHJ5PHV4","Wine fitted bodycon-style evening gown."),("Adrianna Papell Metallic Mesh Draped Bodycon Gown","B0BN2Q39TF","Sage green fitted bodycon-style gown."),("Adrianna Papell Stardust Pleated Bodycon Gown","B0BGDR5XY2","Magenta pleated fitted bodycon-style gown."),("Adrianna Papell Beaded Bodycon Gown","B09PFD9F8R","Silver beaded fitted bodycon-style gown.")],
"wrap-dresses-for-women":[("Betsy & Adam Black Ruched Wrap Dress","B0CDDLJX9Q","Black sleeveless ruched wrap floor dress."),("Calvin Klein Black Ruffle Hem Faux Wrap Dress","B0CPPL77SS","Black ruffle-hem faux wrap dress."),("Betsy & Adam Bordeaux Wrap Knot Dress","B0C69WY3D1","Burgundy long-sleeve wrap knot gown."),("Betsy & Adam Cowl Neck Drape Back Wrap-Style Gown","B0GJG89X66","Teal wrap-style draped formal floor gown."),("Maggy London Long Sleeve Ruched Wrap-Style Gown","B0DQ21H4HG","Ruched wrap-style fitted bodice maxi gown for evening events."),("Calvin Klein One Shoulder Ruched Wrap-Style Gown","B07N1TMBTP","Champagne ruched wrap-style floor gown.")],
"shift-dresses-for-women":[("Alex Evenings Floral Embroidered Shift Dress","B0CKV6YFGJ","Lilac sequin-embroidered straight shift-style dress."),("Calvin Klein Black Shift Dress with Bell Sleeves","B07JW4HBXR","Black knee-length straight shift dress with chiffon bell sleeves."),("Xscape Short Scuba Crepe Ruffle Shift Dress","B0CC6Y1RWB","Navy short off-shoulder straight shift-style dress."),("Adrianna Papell Blue Beaded Shift Dress","B0DN8HB894","Blue sequin straight shift-style short dress."),("Alex Evenings Short Embroidered Shift Dress","B099GMQPTB","Navy silver sequin straight shift-style dress."),("Adrianna Papell Rose Blush Beaded Shift Dress","B0C42DNPT2","Rose blush beaded straight shift-style dress.")],
"fit-and-flare-dresses":[("Calvin Klein Aubergine Fit and Flare Midi Dress","B0F28WBH9B","Aubergine fit and flare midi dress."),("Alex Evenings Floral Fit and Flare Ballgown","B0G16NRSB4","Blue floral fitted-waist fit and flare dress with pockets."),("Adrianna Papell Embellished Mikado Fit and Flare Gown","B0FD5DLNNB","Navy mikado fit and flare formal dress."),("Miusol Black Floral Lace Fit and Flare Maxi Dress","B07JFM7H62","Black lace bodice with full fit and flare chiffon floor skirt."),("J Kara Scallop Beaded Fit and Flare Gown","B07V91BJB4","Purple beaded bodice fit and flare formal gown."),("Betsy & Adam Satin Drop Shoulder Fit and Flare Dress","B0GCBTBV8R","Burgundy satin fit and flare formal floor dress.")],
"peplum-dresses-for-women":[("Alex Evenings Cascade Ruffle Peplum-Style Gown","B0CQDGLB1Z","Sleeveless cascade ruffle peplum-style dress with front slit."),("Xscape Short Scuba Crepe Ruffle Peplum-Style Dress","B0CC6Y1RWB","Navy short off-shoulder ruffle peplum-style dress."),("Betsy & Adam Navy Halter Tiered Ruffle Peplum-Style Gown","B0CDFDCPDC","Navy halter gown with tiered ruffle peplum-style detail."),("Alex Evenings Rosette Peplum-Style Formal Gown","B01N48WX2X","Rosette detail peplum-style formal gown for weddings and galas."),("Adrianna Papell Floral Beaded Godet Peplum-Style Gown","B0CR1W5CR6","Blush pink floral beaded gown with flared peplum-style hem detail."),("Calvin Klein Black Ruffle Hem Peplum-Style Dress","B0CPPL77SS","Black ruffle-hem peplum-style faux wrap dress.")],
"asymmetrical-dresses":[("Xscape One Shoulder Black Ruched Asymmetrical Dress","B0DK649JVS","Black one-shoulder asymmetrical floor-length gown with side slit."),("Xscape Red One Shoulder Asymmetrical Floor Dress","B0DK651XQR","Red one-shoulder asymmetrical floor dress."),("Calvin Klein One Shoulder Ruched Asymmetrical Gown","B07N1TMBTP","Champagne one-shoulder asymmetrical ruched floor gown."),("Betsy & Adam Red One Shoulder Asymmetrical Gown","B0C6YPSBKK","Red one-shoulder asymmetrical floor-length gown."),("Adrianna Papell One Shoulder Jacquard Asymmetrical Gown","B0D952GGXN","Magenta navy one-shoulder asymmetrical gown."),("Xscape High Low Asymmetrical Ballgown","B076DP7C1P","Navy floral full-skirt high-low asymmetrical hem ballgown.")],
"off-shoulder-dresses":[("YMDUCH Off Shoulder Bodycon Long Black Formal Dress","B09VRWM82D","Black floor-length off-shoulder bodycon gown."),("Xscape Long Off Shoulder Black Scuba Crepe Slit Dress","B0C924YB6W","Black off-shoulder floor gown with front slit."),("Xscape Short Off Shoulder Ruffle Dress","B0CC6Y1RWB","Navy short off-shoulder ruffle dress."),("Alex Evenings Sequin Cold Shoulder Off-Shoulder Gown","B083CF7M6V","Stretch sequin off-shoulder-style dress with flutter sleeves."),("Betsy & Adam Satin Drop Shoulder Off-Shoulder Dress","B0GCBTBV8R","Burgundy satin drop-shoulder off-shoulder-style floor dress."),("Alex Evenings Jacquard Off Shoulder Ballgown","B0CC3VLFR5","Full-skirt jacquard off-shoulder ballgown with pockets.")],
"one-shoulder-dresses":[("Xscape One Shoulder Black Ruched Evening Dress","B0DK649JVS","Black one-shoulder floor-length gown with side slit."),("Calvin Klein One Shoulder Ruched Gown","B07N1TMBTP","Champagne one-shoulder ruched floor gown."),("Betsy & Adam Red One Shoulder Prom Gown","B0C6YPSBKK","Red one-shoulder floor-length gown."),("Xscape Red One Shoulder Floor Dress","B0DK651XQR","Red one-shoulder ruffle floor dress."),("Adrianna Papell One Shoulder Jacquard Mermaid Gown","B0D952GGXN","Magenta navy one-shoulder jacquard mermaid gown."),("Adrianna Papell One Shoulder Bow Evening Gown","B0D6HZSTL6","Black one-shoulder stretch crepe gown with bow accent.")],
"strapless-dresses-for-women":[("Adrianna Papell Strapless Draped Jacquard Gown","B0FXHJH646","Teal strapless floral jacquard mermaid gown."),("AMUR Isabell Sweetheart Strapless Gown","B0DHYLZVZC","Red strapless sweetheart pleated gown."),("Betsy & Adam Strapless Midi Dress with Bow","B0CVB51V69","Red strapless midi dress with front bow detail."),("The Drop Carlota Strapless Maxi Dress","B0DDQ5QJ7V","Navy strapless A-line maxi dress."),("AMUR Joyceann Sweetheart Strapless Gown","B0F45GF6RM","Deep indigo strapless sweetheart pleated gown."),("The Drop Hellen Strapless Maxi Dress","B0DK7LS1R1","White strapless bodice maxi dress with natural skirt.")],
"halter-dresses-for-women":[("Adrianna Papell Beaded Halter Long Dress","B07986PHPP","Ivory halter-neck beaded evening gown."),("Betsy & Adam Navy Halter Tiered Ruffle Gown","B0CDFDCPDC","Navy halter gown with tiered ruffle slit."),("Adrianna Papell Wine Halter Mermaid Gown","B0FHJ5PHV4","Wine halter-neck fitted mermaid gown."),("Adrianna Papell Embellished Halter Mikado Gown","B0FD5DLNNB","Navy halter gown with embellished neckline and slit."),("AMUR Lorelie Halter Gown","B0DHYJQQ3W","Lilac halter-tie ruffle pleated gown."),("Adrianna Papell Art Deco Beaded Halter Gown","B09PFDJ4S9","Champagne gold halter-neck beaded blouson gown.")],
"v-neck-dresses-for-women":[("Xscape Long Sleeve Black V-Neck Formal Gown","B0CCB4L5CY","Black long-sleeve V-neck gown with floral applique skirt."),("Betsy & Adam Black Ruched V-Neck Wrap Dress","B0CDDLJX9Q","Black sleeveless V-neck ruched wrap floor dress."),("Adrianna Papell Beaded Cape V-Neck Long Dress","B0D9533QDK","Champagne V-neck beaded gown with cape sleeves."),("Adrianna Papell Green Beaded V-Neck Short Dress","B0DTBT6VZ6","Green sequin V-neck short dress with sheer sleeves."),("Adrianna Papell Blue Beaded V-Neck Short Dress","B0DN8HB894","Blue sequin V-neck short dress with sheer sleeves."),("Betsy & Adam Bordeaux V-Neck Wrap Knot Dress","B0C69WY3D1","Burgundy long-sleeve V-neck wrap knot gown.")],
"sweetheart-dresses":[("AMUR Isabell Sweetheart Neck Gown","B0DHYLZVZC","Red strapless sweetheart neckline pleated gown."),("AMUR Joyceann Sweetheart Gown","B0F45GF6RM","Deep indigo strapless sweetheart pleated gown."),("AMUR Saylor Sweetheart Pleated Gown","B0DPT8XM2H","Lavender sweetheart neckline pleated gown with thin straps."),("Xscape Off Shoulder Sweetheart Black Dress","B0C924YB6W","Black off-shoulder sweetheart floor gown with front slit."),("Xscape Pine Ruffle Sweetheart Dress","B0CGTBP2X9","Dark green off-shoulder sweetheart ruffle gown with slit."),("Alex Evenings Jacquard Sweetheart Ballgown","B0CC3VLFR5","Off-shoulder sweetheart jacquard ballgown with pockets.")],
"illusion-dresses-for-women":[("Alex Evenings Matte Jersey Illusion Sleeve Gown","B099FNS3RH","Black matte jersey gown with sheer illusion sleeves and neckline."),("Alex Evenings Sweetheart Illusion Neckline Gown","B08NYHVHG5","Lavender lace illusion neckline gown with shawl."),("Xscape Black Evening Gown with Beaded Mesh Illusion Sleeves","B09RSWDL5N","Black floor gown with sheer beaded mesh illusion sleeves."),("J Kara Scallop Beaded Illusion Pop Over Gown","B07V91BJB4","Purple gown with sheer beaded illusion bodice overlay."),("Adrianna Papell Beaded Cape Illusion Long Dress","B0D9533QDK","Champagne beaded gown with sheer illusion cape sleeves."),("Adrianna Papell Bead Chiffon Illusion Cape Dress","B0GP9QKFM9","Navy gown with sheer beaded illusion cape overlay.")],
"havana-dresses-for-women":[("Xscape Red Ruffle Havana-Style Floor Dress","B0DK651XQR","Red ruffle floor dress in a vibrant Havana palette."),("Betsy & Adam Red Havana-Style Gown","B0C6YPSBKK","Red floor-length gown for a Havana-inspired evening look."),("Xscape Floral Havana-Style Ballgown","B076DP7C1P","Navy floral full-skirt dress with tropical floral print."),("Alex Evenings Floral Havana-Style Ballgown","B0G16NRSB4","Blue floral A-line dress with pockets, Havana garden-party ready."),("Adrianna Papell Floral Strapless Havana-Style Gown","B0FXHJH646","Teal floral jacquard strapless gown in tropical tones."),("Xscape Pine Ruffle Havana-Style Dress","B0CGTBP2X9","Dark green ruffle off-shoulder gown with slit, Havana ruffle styling.")],
}
TOPICS=[
 ("black-dress-outfits","Black Dress Outfits","Wear Outfits","1595777457583-95e059d581b8","black dress","little black dress, black formal dress, black gown outfit ideas"),
 ("formal-dresses-for-women","Formal Dresses For Women","Wear Outfits","1566174053879-31528523f8ae","formal dress","formal dresses for women, elegant formal gown, occasion dress"),
 ("evening-gowns","Evening Gowns","Wear Outfits","1595777457583-95e059d581b8","evening gown","evening gowns, black tie gown, gala dress"),
 ("cocktail-dresses","Cocktail Dresses","Wear Outfits","1581044777550-4cfa60707c03","cocktail dress","cocktail dresses, semi formal dress, party dress"),
 ("prom-dresses","Prom Dresses","Wear Outfits","1515372039744-b8f02a3ae446","prom dress","prom dresses, prom gown, formal prom look"),
 ("wedding-guest-dresses","Wedding Guest Dresses","Wear Outfits","1529139574466-a303027c1d8b","wedding guest dress","wedding guest dresses, what to wear to a wedding"),
 ("mother-of-the-bride-dresses","Mother Of The Bride Dresses","Wear Outfits","1594633312681-425c7b97ccd1","mother of the bride dress","mother of the bride dresses, elegant mother dress"),
 ("bridesmaid-dresses","Bridesmaid Dresses","Wear Outfits","1509631179647-0177331693ae","bridesmaid dress","bridesmaid dresses, bridal party dress ideas"),
 ("ball-gowns","Ball Gowns","Wear Outfits","1566174053879-31528523f8ae","ball gown","ball gowns, princess gown, full skirt formal dress"),
 ("mermaid-dresses","Mermaid Dresses","Wear Outfits","1595777457583-95e059d581b8","mermaid dress","mermaid dresses, fitted formal gown, hourglass dress"),
 ("flower-girl-dresses","Flower Girl Dresses","Wear Outfits","1519741497674-611481863552","flower girl dress","flower girl dresses, ivory flower girl dress, wedding flower girl outfit"),
 ("pageant-dresses","Pageant Dresses","Wear Outfits","1566174053879-31528523f8ae","pageant dress","pageant dresses, pageant gown, stage dress"),
 ("homecoming-dresses","Homecoming Dresses","Wear Outfits","1515372039744-b8f02a3ae446","homecoming dress","homecoming dresses, hoco dress, short formal dress"),
 ("quinceanera-dresses","Quinceanera Dresses","Wear Outfits","1566174053879-31528523f8ae","quinceanera dress","quinceanera dresses, quince ball gown, 15th birthday dress"),
 ("sweet-16-dresses","Sweet 16 Dresses","Wear Outfits","1515372039744-b8f02a3ae446","sweet 16 dress","sweet 16 dresses, sweet sixteen gown, birthday ball gown"),
 ("debutante-dresses","Debutante Dresses","Wear Outfits","1566174053879-31528523f8ae","debutante dress","debutante dresses, debutante ball gown, white ball gown"),
 ("a-line-dresses-for-women","A Line Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","a line dress","a line dresses for women, a-line gown, flattering formal dress"),
 ("sheath-dresses-for-women","Sheath Dresses For Women","Wear Outfits","1581044777550-4cfa60707c03","sheath dress","sheath dresses for women, fitted cocktail dress, column dress"),
 ("empire-waist-dresses","Empire Waist Dresses","Wear Outfits","1595777457583-95e059d581b8","empire waist dress","empire waist dresses, empire line gown, flowing formal dress"),
 ("tea-length-dresses","Tea Length Dresses","Wear Outfits","1529139574466-a303027c1d8b","tea length dress","tea length dresses, midi formal dress, vintage length dress"),
 ("mini-dresses-for-women","Mini Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","mini dress","mini dresses for women, short party dress, mini dress outfit ideas"),
 ("midi-dresses-for-women","Midi Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","midi dress","midi dresses for women, calf length dress, midi dress outfit ideas"),
 ("maxi-dresses-for-women","Maxi Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","maxi dress","maxi dresses for women, long maxi dress, floor length dress"),
 ("bodycon-dresses-for-women","Bodycon Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","bodycon dress","bodycon dresses for women, fitted dress, bodycon outfit ideas"),
 ("wrap-dresses-for-women","Wrap Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","wrap dress","wrap dresses for women, wrap dress outfit, tie waist dress"),
 ("shift-dresses-for-women","Shift Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","shift dress","shift dresses for women, straight dress, shift dress outfit ideas"),
 ("fit-and-flare-dresses","Fit And Flare Dresses","Wear Outfits","1595777457583-95e059d581b8","fit and flare dress","fit and flare dresses, fit and flare dress outfit ideas"),
 ("peplum-dresses-for-women","Peplum Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","peplum dress","peplum dresses for women, peplum dress outfit ideas"),
 ("asymmetrical-dresses","Asymmetrical Dresses","Wear Outfits","1595777457583-95e059d581b8","asymmetrical dress","asymmetrical dresses, one shoulder dress, asymmetric hem dress"),
 ("off-shoulder-dresses","Off Shoulder Dresses","Wear Outfits","1595777457583-95e059d581b8","off shoulder dress","off shoulder dresses, off the shoulder dress outfit ideas"),
 ("one-shoulder-dresses","One Shoulder Dresses","Wear Outfits","1595777457583-95e059d581b8","one shoulder dress","one shoulder dresses, one shoulder gown, asymmetrical formal dress"),
 ("strapless-dresses-for-women","Strapless Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","strapless dress","strapless dresses for women, strapless gown, bandeau formal dress"),
 ("halter-dresses-for-women","Halter Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","halter dress","halter dresses for women, halter neck gown, halter formal dress"),
 ("v-neck-dresses-for-women","V Neck Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","v neck dress","v neck dresses for women, v-neck gown, plunging neckline dress"),
 ("sweetheart-dresses","Sweetheart Dresses","Wear Outfits","1595777457583-95e059d581b8","sweetheart dress","sweetheart dresses, sweetheart neckline gown, romantic formal dress"),
 ("illusion-dresses-for-women","Illusion Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","illusion dress","illusion dresses for women, illusion neckline gown, sheer lace dress"),
 ("havana-dresses-for-women","Havana Dresses For Women","Wear Outfits","1595777457583-95e059d581b8","havana dress","havana dresses for women, floral tropical dress, Cuba inspired dress"),
]

# Featured images: REQUIRED for every article. Stock lifestyle photo only,
# literally matching the article title subject/color (e.g. black dress article
# must show a woman in a black dress). File: assets/featured/<slug>.jpg
FEATURED_ALT={
 "black-dress-outfits":"Woman wearing an elegant black dress",
 "formal-dresses-for-women":"Woman wearing a purple off-shoulder formal dress",
 "evening-gowns":"Woman wearing a flowing red evening gown outdoors",
 "cocktail-dresses":"Woman wearing a red sequin cocktail dress holding a drink",
 "prom-dresses":"Young women wearing prom dresses together at prom",
 "wedding-guest-dresses":"Woman in a pink wedding guest dress holding a glass at a wedding",
 "mother-of-the-bride-dresses":"Mother of the bride in a gold dress hugging the bride",
 "bridesmaid-dresses":"Bridesmaids wearing matching long bridesmaid dresses holding bouquets",
 "ball-gowns":"Woman wearing a lavender tulle ball gown with a full skirt",
 "mermaid-dresses":"Woman wearing a fitted white mermaid dress with a long train",
 "flower-girl-dresses":"Flower girl wearing an ivory lace flower girl dress holding a small bouquet",
 "pageant-dresses":"Pageant contestant wearing a gold pageant dress and tiara on stage",
 "homecoming-dresses":"Girl wearing a short blush homecoming dress outdoors",
 "quinceanera-dresses":"Girl wearing a pink quinceanera ball gown and crown",
 "sweet-16-dresses":"Girl wearing a pink Sweet 16 ball gown at her birthday party with balloons and cake",
 "debutante-dresses":"Debutante wearing a white debutante ball gown with long gloves",
 "a-line-dresses-for-women":"Woman wearing a blue A-line dress with a full skirt on stone stairs",
 "sheath-dresses-for-women":"Woman wearing a black sheath dress in an elegant hallway",
 "empire-waist-dresses":"Woman wearing a flowing cream empire waist dress outdoors",
 "tea-length-dresses":"Woman wearing an ivory tea length dress",
 "mini-dresses-for-women":"Woman wearing a white cutout mini dress outdoors",
 "midi-dresses-for-women":"Woman wearing a peach floral midi dress in front of classical columns",
 "maxi-dresses-for-women":"Woman wearing a patterned maxi dress on a dirt path",
 "bodycon-dresses-for-women":"Woman wearing a pink form-fitting bodycon dress in a shopping arcade",
 "wrap-dresses-for-women":"Woman wearing a light wrap dress with a tied waist against a turquoise wall",
 "shift-dresses-for-women":"Woman wearing a striped straight shift dress outdoors",
 "fit-and-flare-dresses":"Woman wearing a light blue fit and flare dress with a flared skirt among trees",
 "peplum-dresses-for-women":"Woman wearing a burgundy peplum dress with a ruffled waist",
 "asymmetrical-dresses":"Woman wearing a black one-shoulder asymmetrical dress",
 "off-shoulder-dresses":"Woman wearing a floral off-shoulder dress among greenery",
 "one-shoulder-dresses":"Woman wearing a black sequin one-shoulder dress outdoors",
 "strapless-dresses-for-women":"Woman wearing a sage strapless dress",
 "halter-dresses-for-women":"Woman wearing a turquoise halter neck dress",
 "v-neck-dresses-for-women":"Woman wearing a blue sequin V-neck dress at a party",
 "sweetheart-dresses":"Woman wearing a pink sweetheart neckline dress with bow straps",
 "illusion-dresses-for-women":"Woman wearing a black lace illusion dress with sheer long sleeves",
 "havana-dresses-for-women":"Woman wearing a red Havana-style dress and straw hat beside a vintage car with palm trees",
}
def featured(slug,pre=""):
    assert slug in FEATURED_ALT, f"Missing featured image for {slug}: add assets/featured/{slug}.jpg + FEATURED_ALT entry"
    path=os.path.join(ROOT,"assets","featured",slug+".jpg")
    assert os.path.exists(path), f"Featured image file missing: {path}"
    return f"{pre}assets/featured/{slug}.jpg", FEATURED_ALT[slug]
CATS=["Wear Outfits","Wear Makeup","Wear Watches","Wear Shoes","Wear Jewelry","Wear Hair","Wear Nails","Wear Skin Care"]
def mega(pre):
    cols=""
    for c in CATS:
        links="".join(f'<a href="{pre}blog/{s}/index.html">{t}</a>' for s,t,cat,_,_,_ in TOPICS[:4]) if c=="Wear Outfits" else f'<a href="{pre}blog/index.html">Latest {c} guides</a><a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest boards</a>'
        cols+=f'<div class="mega-col"><h4>{c}</h4>{links}</div>'
    return f'<div class="mega">{cols}</div>'
def head(title,desc,path,pre,image=None,article=False):
    canon=BASE+path; og=image or uns("1595777457583-95e059d581b8")
    graph=[{"@type":"Organization","name":BRAND,"url":BASE+"/","sameAs":[PINTEREST]},{"@type":"WebSite","name":BRAND,"url":BASE+"/"}]
    if article: graph.append({"@type":"Article","headline":title,"description":desc,"image":og,"datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":canon,"author":{"@type":"Organization","name":BRAND},"publisher":{"@type":"Organization","name":BRAND,"url":BASE+"/"}})
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="{pre}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/style.css?v=2"><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph})}</script></head><body>
<div class="cursor"></div><header><a class="logo" href="{pre}index.html">Top <em>Formal</em> Wear</a>
<button class="burger" aria-label="Menu">&#9776;</button><nav>
<a href="{pre}index.html">Home</a>
<span class="has-mega"><a href="{pre}blog/index.html">Categories &#9662;</a>{mega(pre)}</span>
<a href="{pre}blog/index.html">Blog</a><a href="{pre}about/index.html">About</a>
<a class="btn small" href="{PINTEREST}" target="_blank" rel="noopener">Pinterest</a></nav></header>"""
def foot(pre):
    cats="".join(f'<li><a href="{pre}blog/index.html">{c}</a></li>' for c in CATS)
    return f"""<footer><div class="wrap"><div class="foot-grid">
<div><a class="logo" href="{pre}index.html">Top <em>Formal</em> Wear</a>
<p style="margin-top:16px;max-width:360px">Elegant formal dresses, gowns and occasion style guides, with Amazon picks in every article.</p>
<p style="margin-top:18px"><a class="btn light small" href="{PINTEREST}" target="_blank" rel="noopener">Follow on Pinterest</a></p></div>
<div><h4>Categories</h4><ul>{cats}</ul></div>
<div><h4>Explore</h4><ul><li><a href="{pre}index.html">Home</a></li><li><a href="{pre}blog/index.html">All Articles</a></li>
<li><a href="{pre}about/index.html">About Us</a></li><li><a href="{PINTEREST}" target="_blank" rel="noopener">Pinterest Boards</a></li></ul></div></div>
<div class="foot-bottom"><span>&copy; 2026 {BRAND} &middot; {DOMAIN}</span>
<span>As an Amazon Associate we earn from qualifying purchases.</span></div></div></footer>
<script src="{pre}assets/main.js?v=2"></script></body></html>"""
def carousel(slug):
    assert slug in PRODUCTS_BY_SLUG, f'No matching products for {slug}'
    items=""
    for name,asin,note in PRODUCTS_BY_SLUG[slug]:
        items+=f"""<div class="prod"><a href="{buy(asin)}" target="_blank" rel="nofollow sponsored noopener">
<img src="{amz_img(asin)}" alt="{html.escape(name)}" loading="lazy"></a>
<h3>{html.escape(name)}</h3><p>{note}</p>
<a class="btn small" href="{buy(asin)}" target="_blank" rel="nofollow sponsored noopener">Check Price on Amazon</a></div>"""
    return f'<div class="carousel-wrap"><button class="car-btn prev" aria-label="Previous products">&#8592;</button><div class="carousel">{items}</div><button class="car-btn next" aria-label="Next products">&#8594;</button></div>'

def product_reviews(slug,kw):
    # Numbered personalized product reviews: heading starts with product name,
    # image + buy link under each, honest highlights + negatives. No fake
    # ratings, prices or first-hand wear claims.
    likes=["the silhouette does the hard work for you, so styling stays simple","it photographs cleanly from every angle, which matters more than people expect","the neckline frames jewellery beautifully without competing with it","it reads elegant rather than costume-like, so you will wear it again","the shape gives structure without feeling stiff through a long evening","it balances coverage and glamour in a way that suits mixed-age events"]
    watch=["check the size chart against your own measurements, formal sizing runs small","budget time for hemming if you are petite, floor length is unforgiving","steam it the night before, packed creases show under flash","confirm the return window on Amazon before ordering close to your event","try it with your actual shoes and undergarments before deciding","read the newest reviews for fit notes on bust and waist"]
    out=""
    for i,(name,asin,note) in enumerate(PRODUCTS_BY_SLUG[slug]):
        out+=f"""<h3 id="p{i+1}">{i+1}. {html.escape(name)}</h3>
<div class="prod-review"><a href="{buy(asin)}" target="_blank" rel="nofollow sponsored noopener"><img src="{amz_img(asin)}" alt="{html.escape(name)}" loading="lazy"></a>
<div><p>{note} If you are shortlisting a {kw}, this is one of the first I would open, because {likes[i%len(likes)]}. It suits readers who want a polished result without overthinking accessories: add earrings, a clutch and a heel you can actually dance in, and the outfit is finished.</p>
<p><b>Highlights:</b> {note} Elegant, occasion-ready styling that matches this guide exactly, with current sizes and colours to check on Amazon.</p>
<p><b>Negatives to know:</b> {watch[i%len(watch)].capitalize()}. Availability and price change on Amazon, so check the product page before you fall in love with a size.</p>
<p><a class="btn small" href="{buy(asin)}" target="_blank" rel="nofollow sponsored noopener">Check Price on Amazon</a></p></div></div>"""
    return out
def article_body(t,idx):
    slug,title,cat,imgid,kw,keys=t
    secs=[("Why This Look Works",f"A great {kw} does three jobs at once: it fits the dress code, it flatters your shape in photographs, and it stays comfortable from the first greeting to the last dance. Start by deciding the mood you want — timeless, romantic, dramatic or modern — then let silhouette follow that decision instead of chasing every trend. Readers saving {title.lower()} on Pinterest usually succeed when they pick one hero detail, such as a neckline, a sleeve or a skirt shape, and keep everything else calm. That restraint is what makes a formal look expensive rather than busy, and it is also what makes the same dress work again at a different event with new shoes and jewellery."),
    ("Silhouettes To Try First",f"Try at least three silhouettes before you buy any {kw}. An A-line shape defines the waist and skims the hips, so it is the safest first fitting for almost every body. A fitted column or mermaid line creates a longer, more dramatic profile and photographs beautifully at evening events. A fuller skirt adds celebration and movement, especially for dancing and outdoor photographs. Pay attention to where the waist seam sits, how the bodice supports you without constant adjusting, and whether you can sit, climb steps and raise your arms for a hug. Those small tests predict your whole evening better than the mirror alone."),
    ("Fabrics, Colour And Photographs",f"Fabric decides how a {kw} behaves under flash photography. Satin reflects light and looks glamorous, but it can show creases, so steam it before you leave. Chiffon floats, forgives and moves well in warm venues. Crepe drapes cleanly and resists wrinkles through a long dinner. Lace and sequin overlays add texture that cameras love, while velvet gives winter events depth and warmth. Hold your shortlist colours near your face in daylight, then check them with a phone flash. Jewel tones, classic black, navy, burgundy, emerald and soft blush all photograph reliably, while very pale shades need a lining check."),
    ("Our Amazon Picks",f"Below are the Amazon {kw} styles we would shortlist first, each with its product photo and a direct buy link so you can check current sizes, colours and availability on Amazon. Prices and stock change often, so we never print a price here that could be stale by the time you read it. Open two or three favourites, compare the size charts against your own measurements, and read the most recent reviews for fit notes such as runs small or needs hemming. Ordering early leaves time for a simple alteration, which is the difference between a good dress and a dress that looks made for you."),
    ("How To Style The Complete Outfit",f"Style a {kw} with one statement at a time. If the neckline is detailed, choose earrings and skip the necklace. If the dress is plain, a sculptural earring, a metallic clutch or a coloured heel becomes the focal point. Shoes should match the venue: block heels or wedges for grass, strappy sandals for ballrooms, and a backup flat for the last hour. Hair up shows off open backs and statement earrings; soft waves suit romantic necklines. Finish with a wrap, shawl or tailored jacket for the journey home, because formal evenings rarely end as warmly as they begin."),
    ("Fit, Alterations And Care",f"Buy for your largest measurement and tailor the rest. Hemming, taking in the waist and shortening straps are routine alterations that transform fit, so budget time for them when you order. Try the full outfit at home, including undergarments and shoes, and walk, sit and dance for ten minutes. Steam rather than iron delicate fabrics, store the dress hanging in a breathable garment bag, and spot-clean marks the same night. If you are between sizes, the larger size with tailoring almost always looks better than a smaller size pulling at seams in every photograph."),
    ("Final Checklist Before You Buy",f"Before you check out, confirm the dress code, venue surface, weather and how long you will be standing. Check the Amazon size chart, delivery date and return window, and save this guide to Pinterest so your shortlist stays in one place. A {kw} chosen with silhouette, fabric and comfort in that order will serve you for years of invitations, not just one evening. That is the whole philosophy behind Top Formal Wear: fewer, better formal pieces, styled with confidence and photographed beautifully every single time you wear them.")]
    toc="".join(f'<li><a href="#s{i+1}">{h}</a></li>' for i,(h,_) in enumerate(secs))+''.join(f'<li><a href="#p{i+1}">{i+1}. {html.escape(n)}</a></li>' for i,(n,_,_) in enumerate(PRODUCTS_BY_SLUG[slug]))
    body=f'<div class="disclosure"><b>Affiliate disclosure:</b> As an Amazon Associate, Top Formal Wear earns from qualifying purchases made through links on this page, at no extra cost to you. Product photos are shown for identification; check Amazon for current price, sizes and availability.</div>'
    body+=f'<nav class="toc"><h2>Table of Contents</h2><ol>{toc}</ol></nav>'
    for i,(h,p) in enumerate(secs):
        body+=f'<h2 id="s{i+1}">{h}</h2><p>{p}</p>'
        if i==3: body+=carousel(slug)+product_reviews(slug,kw)
        if i==1: body+=f'<div class="callout"><b>Stylist note:</b> photograph your fitting from front, side and back. The back view is what guests see most, and it is the angle shoppers forget to check.</div>'
    words=len(body.split())
    return body,words
def card(t,pre):
    slug,title,cat,imgid,kw,keys=t
    fsrc,falt=featured(slug,pre)
    return f"""<article class="card reveal"><a class="thumb" href="{pre}blog/{slug}/index.html"><img src="{fsrc}" alt="{falt}" loading="lazy"></a>
<div class="card-body"><span class="meta">{cat}</span><h3><a href="{pre}blog/{slug}/index.html">{title}: Amazon Picks & Style Guide</a></h3>
<p>Silhouettes, fabrics, styling and Amazon product picks with photos for {kw} lovers.</p>
<a class="read" href="{pre}blog/{slug}/index.html">Read the guide &rarr;</a></div></article>"""
def write(rel,content):
    path=os.path.join(ROOT,rel);os.makedirs(os.path.dirname(path),exist_ok=True);open(path,"w").write(content);print("wrote",rel)
# remove demo posts
for d in ["cocktail-dresses-guide","evening-gowns-guide","mother-of-the-bride-dresses","plus-size-formal-dresses","prom-dresses-2027","wedding-guest-dresses"]:
    p=os.path.join(ROOT,"blog",d)
    if os.path.isdir(p): shutil.rmtree(p); print("removed demo",d)
if os.path.exists(os.path.join(ROOT,"CNAME")): os.remove(os.path.join(ROOT,"CNAME")); print("removed CNAME")
slides=""
for t in TOPICS[:3]:
    fsrc,falt=featured(t[0]); slides+=f'<div class="slide"><img src="{fsrc}" alt="{falt}"><div class="slide-cap"><span class="tag">{t[2]}</span><h3>{t[1]}</h3><p>Amazon picks with photos, styling and fit guidance.</p><a class="btn light" href="blog/{t[0]}/index.html">Read the Guide</a></div></div>'
cats="".join(f'<a class="cat reveal" href="blog/index.html"><img src="{featured(TOPICS[i%len(TOPICS)][0])[0]}" alt="{c}" loading="lazy"><span>{c}</span></a>' for i,c in enumerate(CATS))
home=head(f"{BRAND} — Formal Dresses, Evening Gowns & Amazon Style Guides","Top Formal Wear: formal dress guides with Amazon affiliate picks, product photos, TOC and styling advice for every occasion.","/","")+f"""
<main><div class="hero"><div class="blob blob1"></div><div class="blob blob2"></div><div class="wrap"><div class="hero-grid">
<div><p class="eyebrow">Formal Wear Style Blog</p><h1>Dress like the <em>main character</em> of the evening</h1>
<p class="lead">Evening gowns, prom dresses, wedding guest style and more — every guide with Amazon product picks, photos and buy links.</p>
<a class="btn" href="blog/index.html">Explore the Guides</a>
<a class="btn" href="{PINTEREST}" target="_blank" rel="noopener" style="background:transparent;color:var(--purple);margin-left:10px">Pinterest Boards</a>
<div class="hero-stats"><div class="glass-card"><b>286</b><span>Pinterest Pins</span></div><div class="glass-card"><b>Weekly</b><span>New Guides</span></div><div class="glass-card"><b>946+</b><span>Pinterest Fans</span></div></div></div>
<div class="hero-img"><img src="{uns('1566174053879-31528523f8ae',1000)}" alt="Woman in an elegant formal gown"></div>
</div></div></div>
<section><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Featured</p><h2>Guides readers <em>save most</em></h2></div></div>
<div class="slider reveal"><div class="slides">{slides}</div><div class="slider-btns"><button class="prev" aria-label="Previous">&#8592;</button><button class="next" aria-label="Next">&#8594;</button></div></div><div class="dots"></div></div></section>
<section style="padding-top:10px"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Categories</p><h2>Shop by <em>category</em></h2></div></div><div class="cats">{cats}</div></div></section>
<section style="padding-top:10px"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Latest Articles</p><h2>Fresh from the <em>blog</em></h2></div><a class="btn" href="blog/index.html">All Articles</a></div>
<div class="grid">{''.join(card(t,'') for t in TOPICS)}</div></div></section></main>"""+foot("")
write("index.html",home)
blog=head(f"Formal Wear Blog — Amazon Dress Guides | {BRAND}","All Top Formal Wear articles with Amazon picks, product photos, TOC and styling guidance.","/blog/","../")+f"""
<main><div class="page-hero"><div class="wrap"><p class="eyebrow">The Blog</p><h1>Formal wear, <em>beautifully explained</em></h1>
<p>Every article includes Amazon product picks with photos, a product carousel and a table of contents.</p></div></div>
<section style="padding-top:30px"><div class="wrap"><div class="grid">{''.join(card(t,'../') for t in TOPICS)}</div></div></section></main>"""+foot("../")
write("blog/index.html",blog)
for idx,t in enumerate(TOPICS):
    slug,title,cat,imgid,kw,keys=t
    body,words=article_body(t,idx)
    desc=f"{title} guide: silhouettes, fabrics, styling, fit tips and Amazon picks with product photos and buy links."
    rel=[TOPICS[(idx+1)%len(TOPICS)],TOPICS[(idx+2)%len(TOPICS)],TOPICS[(idx+3)%len(TOPICS)]]
    fsrc,falt=featured(slug,"../../"); page=head(f"{title}: Amazon Picks & Style Guide | {BRAND}",desc,f"/blog/{slug}/","../../",BASE+f"/assets/featured/{slug}.jpg",article=True)+f"""
<main><article class="article"><div class="wrap" style="width:100%">
<p class="meta"><a href="../index.html">Blog</a> &middot; {cat} &middot; December 21, 2026</p>
<h1>{title}: Amazon Picks &amp; Style Guide</h1>
<p style="font-size:1.18rem;color:var(--muted)">{desc}</p>
<figure class="article-hero"><img src="{fsrc}" alt="{falt}"><figcaption>{falt}</figcaption></figure>
{body}
<div class="callout"><b>Save this guide:</b> pin it from our <a class="inline" href="{PINTEREST}" target="_blank" rel="noopener">Pinterest boards</a> so it is ready when your invitation arrives.</div>
</div></article>
<section class="related"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">Keep Reading</p><h2>More formal <em>inspiration</em></h2></div></div>
<div class="grid">{''.join(card(r,'../../') for r in rel)}</div></div></section></main>"""+foot("../../")
    write(f"blog/{slug}/index.html",page); print(slug,"words~",words)
about=head(f"About {BRAND}","About Top Formal Wear, a Pinterest-first formal style blog with Amazon affiliate guides.","/about/","../")+f"""
<main><div class="page-hero"><div class="wrap"><p class="eyebrow">About Us</p><h1>Elegance, <em>without the guesswork</em></h1>
<p>Top Formal Wear helps women choose formal dresses with honest fit, fabric and styling guidance. Every article features Amazon picks with product photos.</p></div></div>
<section style="padding-top:20px"><div class="wrap" style="max-width:820px">
<h2>Affiliate disclosure</h2><p style="font-size:1.08rem;color:#43254a">As an Amazon Associate we earn from qualifying purchases made through links on this site, at no extra cost to you. Prices and availability change on Amazon, so always check the product page before buying.</p>
</div></section></main>"""+foot("../")
write("about/index.html",about)
write("404.html",head(f"Page Not Found | {BRAND}","Page not found.","/404.html","")+f'<main><div class="page-hero"><div class="wrap"><p class="eyebrow">404</p><h1>This dress <em>left the party</em></h1><p style="margin-top:30px"><a class="btn" href="blog/index.html">Browse the Blog</a></p></div></div></main>'+foot(""))
urls=["/","/blog/","/about/"]+[f"/blog/{t[0]}/" for t in TOPICS]
write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls)+"</urlset>\n")
write("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
write("llms.txt",f"# {BRAND}\n> Formal wear guides with Amazon affiliate picks. Pinterest {PINTEREST}\n\n## Guides\n"+"".join(f"- [{t[1]}]({BASE}/blog/{t[0]}/)\n" for t in TOPICS))
print("DONE",len(urls))
