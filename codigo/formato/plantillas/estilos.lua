-- Pasa los estilos de Word a funciones de Typst y quita los saltos de página de Word
local funciones = {["Rótulo"] = "rotulo", ["Título de tabla"] = "titulo_tabla", ["Nota"] = "nota",
                   ["Portada"] = "portada"}

function Div(div)
  local funcion = funciones[div.attributes["custom-style"]]
  if div.identifier == "refs" then funcion = "referencias" end
  if not funcion then return nil end
  local bloques = pandoc.List({pandoc.RawBlock("typst", "#" .. funcion .. "[")})
  bloques:extend(div.content)
  bloques:insert(pandoc.RawBlock("typst", "]"))
  return bloques
end

function RawBlock(crudo)
  if crudo.format == "openxml" then return pandoc.RawBlock("typst", "#pagebreak(weak: true)") end
end

-- Una fórmula que ocupa el párrafo entero no necesita espacio duro detrás de las imágenes
function Image(imagen)
  return pandoc.RawInline("typst", '#image("' .. imagen.src .. '", width: 100%)')
end

-- La cita ya viene escrita por citeproc
function Cite(cita)
  return cita.content
end
