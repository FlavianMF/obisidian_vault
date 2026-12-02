---
title: "React: ler estado atual depois de await com useRef"
type: pattern
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [pattern, traycer-stellar-beaver-475de3cf1b9e]
candidate_id: "5080c45a"
tier: "L2"
score: 0.8
provenance: sb-nightly-triage
confidence: low
---

# React: ler estado atual depois de await com useRef

## Contexto
Quando lidamos com operações assíncronas em React, como chamadas a APIs, é comum precisar atualizar o estado após a conclusão dessas operações. No entanto, se o estado for atualizado durante a renderização e uma operação assíncrona ainda estiver em execução, pode ocorrer problemas de concorrência.

## Detalhes
Um padrão comum é usar um handler async para realizar uma operação assíncrona, como uma chamada a API, e depois atualizar o estado usando `setData`. No entanto, se o valor do estado capturado na renderização for usado após o `await`, pode ocorrer problemas porque o valor do estado pode ter mudado desde a renderização.

Para resolver esse problema, é recomendável usar `useRef` para armazenar o valor atualizado do estado. O `ref` é uma forma de armazenar valores que persistem entre renders, mas não causam re-renderização quando são atualizados.

Aqui está um exemplo de como fazer isso:

```jsx
import React, { useState, useRef } from 'react';

const MyComponent = () => {
  const [data, setData] = useState(null);
  const dataRef = useRef(data);

  const fetchData = async () => {
    // Simula uma chamada a API
    const response = await fetch('https://api.example.com/data');
    const result = await response.json();

    // Atualiza o ref com o novo valor
    dataRef.current = result;

    // Atualiza o estado
    setData(result);
  };

  return (
    <div>
      <button onClick={fetchData}>Fetch Data</button>
      {data ? <p>Data: {JSON.stringify(data)}</p> : <p>Loading...</p>}
    </div>
  );
};

export default MyComponent;
```

## Próximos passos
- Testar o componente com fake timers para simular a chegada de dados no meio do POST.
- Verificar se o valor do estado é atualizado corretamente após a chamada assíncrona.
- Considerar o uso de hooks como `useEffect` para garantir que o estado seja atualizado corretamente.

## Conexões
- [[Design de Interface com Agente]]
