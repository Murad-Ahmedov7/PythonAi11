
# ilk 15 deq sual cavab

#Decision Tree and Rf

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
from sklearn.model_selection import train_test_split




# Decision Tree Terminləri

# 1)Root Node (Kök Düyün)

# Ağacın başlanğıc nöqtəsi

# Bütün məlumatlar buradan bölünməyə başlayır

# Məsələn: “Rəngi qırmızıdır?” sualı root node ola bilər



# 2)Decision Node (Qərar Düyünü / Daxili Düyün)

# Kökdən sonra gələn və məlumatı bölən düyünlər

# Hər bir düyün müəyyən xüsusiyyətə görə qruplar yaradır

# Məsələn: “Yumşaqdır?” sualı decision node ola bilər

# Leaf Node (Yarpaqlar / Son Düyün)

# Ağacın nəticə verdiyi düyünlər




# 3) Leaf node-da artıq proqnoz və ya nəticə var, yeni qərar verilmir

# Məsələn: “Alma”, “Banan”, “Kivi” leaf node-dur



# 4)Subtree (Alt Ağac)

# Decision node-dan başlayan və leaf node ilə bitən ağacın kiçik hissəsi

# Hər decision node öz subtree-inə malikdir

# Başqa sözlə, subtree ağacın bir kiçik hissəsi, özü də kiçik bir ağacdır



# 5)Entropy (Entropiya)

# Dataset-dəki qarışıqlıq və qeyri-müəyyənlik səviyyəsini ölçən göstərici

# Dataset tam qarışıqdırsa → entropy yüksək

# Dataset tam təmizdirsə → entropy = 0


# 6)Information Gain (Məlumat Qazancı / IG)


3️⃣ Fərq (Information Gain)
𝐼
𝐺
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
𝑊
𝑒
𝑖
𝑔
ℎ
𝑡
𝑒
𝑑
 
𝐸
𝑛
𝑡
𝑟
𝑜
𝑝
𝑦
 
𝑜
𝑓
 
𝑠
𝑢
𝑏
𝑔
𝑟
𝑜
𝑢
𝑝
𝑠
IG=Entropy(S)−Weighted Entropy of subgroups
𝐼
𝐺
=
0.881
−
0.583
≈
0.298
IG=0.881−0.583≈0.298

✅ Nəticə: Decision Tree tətbiqindən sonra qarışıqlıq azaldı

Başlanğıc qarışıqlıq = 0.881

Bölmədən sonra = 0.583

Fərq = 0.298 → bu bölmə ilə məlumat daha “təmiz” oldu

4️⃣ Sadə desək

Başlanğıc qarışıqlıq: dataset qarışıqdır, proqnoz qeyri-müəyyəndir

Decision Tree tətbiq etdikdən sonra: məlumat xüsusiyyətlərə görə qruplara ayrılır, qarışıqlıq azalır, nəticələr daha dəqiq olur