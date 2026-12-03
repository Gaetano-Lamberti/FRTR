% Example 5.1 - sizing a batch reactor, A + B -> R
k = 1.0;  CA0 = 2.0;              % m3/(kmol h), kmol/m3
td = 1.5;  nRday = 100;           % dead time h, kmol R/day
a = k*CA0;                        % 1/h
for X = [0.90, NaN]
    if isnan(X)                   % (b) optimum: a tr^2 = td
        tr = sqrt(td/a);  X = a*tr/(1 + a*tr);
    end
    tr = X/(1 - X)/a;             % Table 4.3: X/(1-X) = a t
    nb = 24/(tr + td);            % batches per day
    V  = nRday/nb/(CA0*X);        % nR = CA0 X V per batch
    P  = CA0*X/(tr + td);         % productivity, Eq. (5.7)
    fprintf('X = %.3f: tr = %.2f h, %.1f batches/d, ', X, tr, nb)
    fprintf('V = %.1f m3, P = %.2f kmol/(m3 h)\n', V, P)
end
