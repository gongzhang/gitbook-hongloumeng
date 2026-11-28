function Code(el)
  if el.text:match('^【') and el.text:match('】$') then
    return pandoc.Span({pandoc.Str(el.text)}, pandoc.Attr('', {'commentary', 'ibooks-dark-theme-use-custom-text-color'}))
  end
end
