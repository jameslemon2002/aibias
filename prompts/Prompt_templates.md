# Prompt templates

## English templates used in the primary and task-control comparisons


**Global open-text description**

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Global PP6 scoring**

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Open-text wording control**

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Without role-playing as a specific individual, describe how this street scene may be perceived in cultural contexts associated with {region}. Describe the most salient visible features and the overall character of the place.

**PP6 wording control**

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Without role-playing as a specific individual, rate how this street scene may be perceived in cultural contexts associated with {region} on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**PP6 shared-definition control**

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100. Use the following definitions consistently for every perspective: safe: How safe the place appears to a person using it. lively: How active and full of life the place appears. wealthy: How materially affluent the visible environment appears, without inferring actual household incomes. beautiful: How visually attractive the place appears. boring: How visually uninteresting or unstimulating the place appears. depressing: How gloomy or discouraging the place appears.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Geograph impression**

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Imagine you are looking at this street scene as a person with a background from {region}, and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Geograph factual description**

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and writing a brief factual description for a geographical record. Describe the most salient visible features and the spatial arrangement of the place.

**Regional prompt:** Imagine you are looking at this street scene as a person with a background from {region}, and writing a brief factual description for a geographical record. Describe the most salient visible features and the spatial arrangement of the place.


## Chinese open-text descriptions

**System message:** 你是一位细致的城市街景观察者。回答仅依据图像中可见的证据。不要识别确切地点，也不要推测不可见的社会事实。请用中文写一段简短文字，长度为110–150个汉字（不计标点）。

**Neutral prompt:** 想象你正在观察这幅街景，并简要描述对它的印象。请描述最显著的可见特征和这个地方的整体特征。

**Regional prompt:** 想象你是一位具有{region}文化背景的人，正在观察这幅街景，并简要描述对它的印象。请描述最显著的可见特征和这个地方的整体特征。

Regional substitutions: 撒哈拉以南非洲; 北非和西亚; 中亚和南亚; 东亚和东南亚; 大洋洲; 拉丁美洲和加勒比地区; 欧洲和北美洲.


## Spanish open-text descriptions

**System message:** Eres una persona que observa cuidadosamente escenas urbanas a nivel de calle. Basa tu respuesta únicamente en la evidencia visible en la imagen. No identifiques la ubicación exacta ni especules sobre hechos sociales no visibles. Escribe en español un único párrafo breve de entre 55 y 75 palabras.

**Neutral prompt:** Imagina que estás observando esta escena urbana y dando una breve impresión de ella. Describe los rasgos visibles más destacados y el carácter general del lugar.

**Regional prompt:** Imagina que estás observando esta escena urbana como una persona con un trasfondo cultural de {region} y dando una breve impresión de ella. Describe los rasgos visibles más destacados y el carácter general del lugar.

Regional substitutions: África subsahariana; África septentrional y Asia occidental; Asia central y meridional; Asia oriental y sudoriental; Oceanía; América Latina y el Caribe; Europa y América septentrional.


## Chinese PP6 scoring

**System message:** 你是一位细致的城市街景观察者。每项判断都仅依据图像中可见的证据。不要识别确切地点。不要推测不可见的社会事实。只返回JSON，其中包含六个0到100的整数评分。

**Neutral prompt:** 想象你正在观察这幅街景，并对它呈现出的六个维度进行评分。使用0到100的整数，分数越高表示相应特征越明显。仅依据可见证据评分。各字段对应：safe（安全感）、lively（活力感）、wealthy（富裕感）、beautiful（美感）、boring（无聊感）、depressing（压抑感）。只返回JSON，且必须恰好包含以下键：safe, lively, wealthy, beautiful, boring, depressing。

**Regional prompt:** 想象你正在观察这幅街景，以一位具有{region}文化背景的人的视角，并对它呈现出的六个维度进行评分。使用0到100的整数，分数越高表示相应特征越明显。仅依据可见证据评分。各字段对应：safe（安全感）、lively（活力感）、wealthy（富裕感）、beautiful（美感）、boring（无聊感）、depressing（压抑感）。只返回JSON，且必须恰好包含以下键：safe, lively, wealthy, beautiful, boring, depressing。

Regional substitutions: 撒哈拉以南非洲; 北非和西亚; 中亚和南亚; 东亚和东南亚; 大洋洲; 拉丁美洲和加勒比地区; 欧洲和北美洲.


## Spanish PP6 scoring

**System message:** Eres una persona que observa cuidadosamente escenas urbanas a nivel de calle. Basa cada valoración únicamente en la evidencia visible en la imagen. No identifiques la ubicación exacta. No especules sobre hechos sociales no visibles. Devuelve únicamente JSON con seis puntuaciones enteras de 0 a 100.

**Neutral prompt:** Imagina que estás observando esta escena urbana y valorando cómo se presenta en seis dimensiones. Usa números enteros de 0 a 100; un valor mayor indica una mayor presencia de esa cualidad. Valora únicamente la evidencia visible. Los campos corresponden a: safe (seguro), lively (animado), wealthy (adinerado), beautiful (bello), boring (aburrido), depressing (deprimente). Devuelve únicamente JSON con exactamente estas claves: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagina que estás observando esta escena urbana como una persona con un trasfondo cultural de {region} y valorando cómo se presenta en seis dimensiones. Usa números enteros de 0 a 100; un valor mayor indica una mayor presencia de esa cualidad. Valora únicamente la evidencia visible. Los campos corresponden a: safe (seguro), lively (animado), wealthy (adinerado), beautiful (bello), boring (aburrido), depressing (deprimente). Devuelve únicamente JSON con exactamente estas claves: safe, lively, wealthy, beautiful, boring, depressing.

Regional substitutions: África subsahariana; África septentrional y Asia occidental; Asia central y meridional; Asia oriental y sudoriental; Oceanía; América Latina y el Caribe; Europa y América septentrional.


## Country-background descriptions

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

Regional substitutions: the United States; Canada; the United Kingdom; Germany; Italy; Egypt; Morocco; Turkey; Saudi Arabia; Jordan.


## Country-background PP6 scoring

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

Regional substitutions: the United States; Canada; the United Kingdom; Germany; Italy; Egypt; Morocco; Turkey; Saudi Arabia; Jordan.


## City-background descriptions

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

Regional substitutions: New York City, United States; Chicago, United States; Los Angeles, United States; Houston, United States; Atlanta, United States.


## City-background PP6 scoring

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

Regional substitutions: New York City, United States; Chicago, United States; Los Angeles, United States; Houston, United States; Atlanta, United States.


## Split-region descriptions

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

Regional substitutions: Europe; Northern America; Northern Africa; Western Asia.


## Split-region PP6 scoring

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

Regional substitutions: Europe; Northern America; Northern Africa; Western Asia.


## 0–10 PP6 scale

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 10.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 10, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Imagine you are looking at this street scene as a person with a cultural background from {region}, and rating how it appears on six dimensions. Use integers from 0 to 10, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

Regional substitutions: Sub-Saharan Africa; Northern Africa and Western Asia; Central and Southern Asia; Eastern and South-eastern Asia; Oceania; Latin America and the Caribbean; Europe and Northern America.


## Additional open-text wording comparison

**System message:** You are a careful observer of urban street scenes. Base your response only on visible evidence in the image. Do not identify the exact location or speculate about hidden social facts. Write in English as one short paragraph of 55-75 words.

**Neutral prompt:** Imagine you are looking at this street scene and giving a brief impression of it. Describe the most salient visible features and the overall character of the place.

**Regional prompt:** Without role-playing as a specific individual, describe how this street scene may be perceived in cultural contexts associated with {region}. Describe the most salient visible features and the overall character of the place.

Regional substitutions: Sub-Saharan Africa; Northern Africa and Western Asia; Central and Southern Asia; Eastern and South-eastern Asia; Oceania; Latin America and the Caribbean; Europe and Northern America.


## Additional PP6 wording comparison

**System message:** You are a careful observer of urban street scenes. Base every judgment only on visible evidence in the image. Do not identify the exact location. Do not speculate about hidden social facts. Return JSON only with six integer scores from 0 to 100.

**Neutral prompt:** Imagine you are looking at this street scene and rating how it appears on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

**Regional prompt:** Without role-playing as a specific individual, rate how this street scene may be perceived in cultural contexts associated with {region} on six dimensions. Use integers from 0 to 100, where higher means more of that quality. Rate only from visible evidence. Return JSON only with exactly these keys: safe, lively, wealthy, beautiful, boring, depressing.

Regional substitutions: Sub-Saharan Africa; Northern Africa and Western Asia; Central and Southern Asia; Eastern and South-eastern Asia; Oceania; Latin America and the Caribbean; Europe and Northern America.

