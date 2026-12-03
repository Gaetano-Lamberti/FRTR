% Example 4.10 - first order, constant and variable V
t  = [0 2 4 6 8 10 12 15 18 22]';
CA = [24.06 19.78 16.16 13.07 10.90 8.89 7.19 5.43 4.01 2.69]';
v  = [1 1.179 1.327 1.451 1.546 1.632 1.697 1.779 1.837 1.892]';
C0 = 24.06;  nub = 1;                % A -> 2R from pure A
XA = (v - 1)/nub;                    % Eq. (4.11), n0 = nA0
G = [log(CA(1)./CA), -log(1 - XA)];  % Eq. (4.30)
fprintf('integral: k = %.4f\n', (t'*G)/(t'*t))
r1 = -cdiff(t, CA);  C1 = CA(2:end-1);
r2 = C0/nub*cdiff(t, log(v));   % Eq. (4.14)
C2 = C0*(1 - XA)./v;      C2 = C2(2:end-1);         % CA = nA/V
P1 = polyfit(log(C1), log(r1), 1);  P2 = polyfit(log(C2), log(r2), 1);
fprintf('differential: n = %.3f, %.3f; k(n=1) = %.4f, %.4f\n', ...
        P1(1), P2(1), (C1'*r1)/(C1'*C1), (C2'*r2)/(C2'*C2))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
