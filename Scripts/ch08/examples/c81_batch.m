% Case study 8.1 - batch reactor: 7 h of reaction + 1 h of dead time
hi_data
Xb = fzero(@(x) t_batch(x) - tr, [0, Xe - 1e-9]);   % Goal Seek: t(X) = 7 h
nb = 24/(tr + td);                            % batches per day
nHIb = 200/0.12791/nb;                        % mol HI per batch
VB = nHIb/(2*CA0*Xb);                         % nHI = 2 CA0 X V
fprintf('X(7 h) = %.3f = %.0f%% of Xe\n', Xb, 100*Xb/Xe)
fprintf('%d batches/day, %.0f mol HI each, V = %.1f m3\n', nb, nHIb, VB)
for x = [0.90 0.95 0.99]                      % cost of approaching equilibrium
    fprintf('t for %.0f%% of Xe: %.1f h\n', 100*x, t_batch(x*Xe))
end
