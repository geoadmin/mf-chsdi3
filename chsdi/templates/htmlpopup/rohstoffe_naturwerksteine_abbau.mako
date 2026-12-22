<%inherit file="base.mako"/>

<%def name="table_body(c, lang)">
    <%
        layer = c['layerBodId']
        lang = lang if lang in ('fr','it','en') else 'de'
        stkind_text = 'stkind_%s' %lang
        ltkinds_text = 'ltkinds_%s' %lang
    %>

    <tr>
        <td class="cell-left">${_(layer + '.obname')}</td>
        <td>${c['attributes']['obname'] or '-'}</td>
    </tr>
    % if c['attributes']['type'] == 'mining':
        <tr>
            <td class="cell-left">${_(layer + '.cpkind')}</td>
            <td>${c['attributes']['cpkind'] or '-'}</td>
        </tr>
    % endif
    <tr>
        <td class="cell-left">${_(layer + '.stkind')}</td>
        <td>${c['attributes'][stkind_text] or '-'}</td>
    </tr>
    % if c['attributes']['type'] == 'mining':
        <tr>
            <td class="cell-left">${_(layer + '.ltkinds')}</td>
            <td>${c['attributes'][ltkinds_text] or '-'}</td>
        </tr>
        <tr>
            <td class="cell-left">${_(layer + '.trade_name')}</td>
            <td>${c['attributes']['trade_name'] or '-'}</td>
        </tr>
        <tr>
            <td class="cell-left">${_(layer + '.purl')}</td>
            % if c['attributes']['purl'] is None or c['attributes']['purl'] == '-':
                <td>-</td>
            % else:
                <td><a target="_blank" href="${c['attributes']['purl']}">${_('link')}</a></td>
            % endif
        </tr>
    % endif
    <tr>
        <td class="cell-left">${_(layer + '.swissgeol_link')}</td>
        % if c['attributes']['swissgeol_link'] is None or c['attributes']['swissgeol_link'] == '-':
            <td>-</td>
        % else:
            <td><a target="_blank" href="${c['attributes']['swissgeol_link']}">${_('link')}</a></td>
        % endif
    </tr>
</%def>
