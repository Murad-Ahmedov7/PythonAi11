
# ilk 15 deq sual cavab

#Decision Tree and Rf

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
from sklearn.model_selection import train_test_split




Decision Tree Terminləri

Root Node (Kök Düyün)

Ağacın başlanğıc nöqtəsi

Bütün məlumatlar buradan bölünməyə başlayır

Məsələn: “Rəngi qırmızıdır?” sualı root node ola bilər

Decision Node (Qərar Düyünü / Daxili Düyün)

Kökdən sonra gələn və məlumatı bölən düyünlər

Hər bir düyün müəyyən xüsusiyyətə görə qruplar yaradır

Məsələn: “Yumşaqdır?” sualı decision node ola bilər

Leaf Node (Yarpaqlar / Son Düyün)

Ağacın nəticə verdiyi düyünlər

Leaf node-da artıq proqnoz və ya nəticə var, yeni qərar verilmir

Məsələn: “Alma”, “Banan”, “Kivi” leaf node-dur

Subtree (Alt Ağac)

Decision node-dan başlayan və leaf node ilə bitən ağacın kiçik hissəsi

Hər decision node öz subtree-inə malikdir

Başqa sözlə, subtree ağacın bir kiçik hissəsi, özü də kiçik bir ağacdır

Entropy (Entropiya)

Dataset-dəki qarışıqlıq və qeyri-müəyyənlik səviyyəsini ölçən göstərici

Dataset tam qarışıqdırsa → entropy yüksək

Dataset tam təmizdirsə → entropy = 0

Formula:

𝐸
𝑛
𝑡
𝑟
𝑜
𝑝
𝑦
(
𝑆
)
=
−
∑
𝑖
=
1
𝑛
𝑝
𝑖
⋅
log
⁡
2
(
𝑝
𝑖
)
Entropy(S)=−
i=1
∑
n
	​

p
i
	​

⋅log
2
	​

(p
i
	​

)

Information Gain (Məlumat Qazancı / IG)

Bir xüsusiyyətlə məlumatı bölməklə qarışıqlığın azaldığını ölçür

Formula:

𝐼
𝐺
(
𝑆
,
𝐴
)
=
𝐸
𝑛
𝑡
𝑟
𝑜
𝑝
𝑦
(
𝑆
)
−
∑
𝑣
∈
𝑉
𝑎
𝑙
𝑢
𝑒
𝑠
(
𝐴
)
∣
𝑆
𝑣
∣
∣
𝑆
∣
⋅
𝐸
𝑛
𝑡
𝑟
𝑜
𝑝
𝑦
(
𝑆
𝑣
)
IG(S,A)=Entropy(S)−
v∈Values(A)
∑
	​

∣S∣
∣S
v
	​

∣
	​

⋅Entropy(S
v
	​

)

Ən böyük IG verən xüsusiyyət decision node kimi seçilir

Gini Impurity

Entropy-ə alternativ, qarışıqlığı ölçən başqa metod

Dəyərlər 0 (tam təmiz) – 1 (tam qarışıq) arasında dəyişir

Pruning (Kəsmə / Ağacın optimizasiyası)

Overfitting-i azaltmaq üçün ağacın bəzi düyünlərini silmək

Daha kiçik, daha ümumiləşmiş model əldə edilir

Depth (Dərinlik)

Ağacın kökdən ən dərin leaf node-a qədər olan səviyyə sayı

Split (Bölmə)

Decision node-un dataset-i alt qruplara ayırması